from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str
    email: EmailStr
    password: str
    lang: str = "ru"
    time_zone: str | None = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str
