import time

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from .db import query, query_one
from .logging_config import logger
from .models import LoginRequest

app = FastAPI(title="secdev-seed-s06-s08")
templates = Jinja2Templates(directory="app/templates")


# Добавляем обработчик, чтобы внутренний сервер не перехватил ошибку и не вывел её небезопасно
@app.middleware("http")
async def security_headers(request: Request, call_next):
    try:
        resp = await call_next(request)
    except StarletteHTTPException:
        raise
    except Exception:
        logger.exception("Unhandled error at %s", request.url.path)
        resp = JSONResponse({"detail": "Internal error"}, status_code=500)

    resp.headers.setdefault("X-Content-Type-Options", "nosniff")
    resp.headers.setdefault("X-Frame-Options", "DENY")
    resp.headers.setdefault("Referrer-Policy", "no-referrer")
    resp.headers.setdefault("Content-Security-Policy", "default-src 'self'")
    return resp


@app.get("/", response_class=HTMLResponse)
def index(request: Request, msg: str | None = None):
    # XSS: намеренно рендерим message без экранирования через шаблон (см. index.html)
    return templates.TemplateResponse(
        "index.html", {"request": request, "message": msg or "Hello!"}
    )


@app.get("/echo", response_class=HTMLResponse)
def echo(request: Request, msg: str | None = None):
    return templates.TemplateResponse(
        "index.html", {"request": request, "message": msg or ""}
    )


@app.get("/search")
def search(q: str | None = Query(default=None, min_length=1, max_length=32)):
    # Безопасная параметризация LIKE.
    if q:
        pattern = f"%{q}%"
        items = query(
            "SELECT id, name, description FROM items WHERE name LIKE ?",
            (pattern,),
        )
    else:
        items = query("SELECT id, name, description FROM items LIMIT 10")
    return JSONResponse(content={"items": items})


ATTEMPTS: dict[str, list[float]] = {}
WINDOW, LIMIT = 60.0, 5  # 5 попыток за 60 секунд


def too_many(key: str) -> bool:
    now = time.monotonic()
    bucket = [t for t in ATTEMPTS.get(key, []) if (now - t) < WINDOW]
    ATTEMPTS[key] = bucket
    if len(bucket) >= LIMIT:
        return True
    bucket.append(now)
    return False


@app.post("/login")
def login(payload: LoginRequest, request: Request):
    # Параметризованный запрос: закрываем обход авторизации через username="admin'-- "
    key = f"{payload.username}:{request.client.host}"
    if too_many(key):
        raise HTTPException(status_code=429, detail="Too Many Attempts")
    row = query_one(
        "SELECT id, username FROM users WHERE username = ? AND password = ?",
        (payload.username, payload.password),
    )
    if not row:
        logger.info(
            "login failed user=%s, ip=%s", payload.username, request.client.host
        )
        raise HTTPException(status_code=401, detail="Invalid credentials")
    # фиктивный токен
    logger.info("login success user=%s ip=%s", row["username"], request.client.host)
    return {"status": "ok", "user": row["username"], "token": "dummy"}
