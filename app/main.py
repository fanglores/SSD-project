from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from starlette.status import HTTP_401_UNAUTHORIZED

from .db import query, query_one
from .models import LoginRequest

app = FastAPI(title="secdev-seed-s06-s08")
templates = Jinja2Templates(directory="app/templates")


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


@app.post("/login")
def login(payload: LoginRequest):
    # Параметризованный запрос: закрываем обход авторизации через username="admin'-- "
    sql = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    row = query_one(sql, (payload.username, payload.password))
    if not row:
        raise HTTPException(
            status_code=HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )
    # фиктивный токен
    return {"status": "ok", "user": row["username"], "token": "dummy"}


# --- Минимальный набор security-заголовков ---
@app.middleware("http")
async def security_headers(request: Request, call_next):
    resp = await call_next(request)
    resp.headers.setdefault("X-Content-Type-Options", "nosniff")
    resp.headers.setdefault("X-Frame-Options", "DENY")
    resp.headers.setdefault("Referrer-Policy", "no-referrer")
    resp.headers.setdefault("Content-Security-Policy", "default-src 'self'")
    return resp


# --- Безопасный обработчик неожиданных ошибок (без утечки деталей) ---
@app.exception_handler(Exception)
async def _unhandled(request: Request, exc: Exception):
    return JSONResponse({"detail": "Internal error"}, status_code=500)
