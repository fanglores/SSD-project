from pydantic import BaseModel, constr

Username = constr(min_length=1, max_length=48)
Password = constr(min_length=1, max_length=128)


class LoginRequest(BaseModel):
    username: Username
    password: Password
