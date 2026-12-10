from pydantic import BaseModel, EmailStr

class User(BaseModel):
    """
    Базовая модель для создания пользователя
    """
    name: str
    email: EmailStr
    password: str
    lang: str = "ru"
    time_zone: str | None = None

class UserLogin(BaseModel):
    """
    Базовая модель для автороизации пользователя
    """
    email: EmailStr
    password: str

class UserOut(BaseModel):
    """
    Базовая модель для получения информации о пользователе
    После того как он вошел
    """
    name: str
    email: EmailStr
    lang: str
    time_zone: str | None = None