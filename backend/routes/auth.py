import os

from datetime import datetime, timezone, timedelta

import jwt

from fastapi import HTTPException, APIRouter, status, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

from psycopg.errors import UniqueViolation

from models.user import User, UserLogin, UserOut
import data.user as user_data


security = HTTPBearer(auto_error=False)

router = APIRouter(prefix="/auth")

ph = PasswordHasher()


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(user: User):
    user.email = user.email.lower()
    user_type = "user"
    state = "active"

    user_find = await user_data.get_by_email(user.email)
    
    if user_find:
        raise HTTPException(409, "Email was registered")

    user_exists = await user_data.check_exist()

    if not user_exists:
        user_type = "admin"

    password_hash = ph.hash(user.password)

    try: 
        await user_data.create(
            user.name,
            datetime.now(timezone.utc),
            datetime.now(timezone.utc),
            state,
            user_type,
            user.email,
            password_hash,
            user.lang,
            user.time_zone
        )
    except UniqueViolation:
        raise HTTPException(409, "Email was registered")


@router.post("/login")
async def login(user: UserLogin):
    user.email = user.email.lower()

    user_find = await user_data.get_by_email(user.email)

    if user_find is None or user_find["state"] != "active":
        raise HTTPException(401, "Email or password was wrong")

    try:
        ph.verify(user_find["password_hash"], user.password)
    except VerifyMismatchError:
        raise HTTPException(401, "Email or password was wrong")

    deadline = datetime.now(timezone.utc) + timedelta(minutes=15)

    access_token = jwt.encode(
        payload = {
            "sub" : str(user_find["id"]),
            "exp": deadline
        },
        key=os.environ["JWT_SECRET"],
        algorithm="HS256"
    )

    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me/", response_model=UserOut)
async def me(token: HTTPAuthorizationCredentials = Depends(security)):
    if token is None:
        raise HTTPException(401, "Invalid token")
    
    try:
        user_id = jwt.decode(token.credentials, os.environ["JWT_SECRET"], algorithms=["HS256"])["sub"]
    except jwt.PyJWTError:
        raise HTTPException(401, "Invalid token")

    user_found = await user_data.get_by_id(user_id)

    if user_found is None:
        raise HTTPException(401, "Invalid token")

    return user_found
