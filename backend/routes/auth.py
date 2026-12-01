from datetime import datetime, timezone

from fastapi import HTTPException, APIRouter, status

from argon2 import PasswordHasher

from models.user import User
import data.user as user_data

router = APIRouter()

@router.post("/auth/register", status_code=status.HTTP_201_CREATED)
async def register(user: User):
    user.email = user.email.lower()
    user_type = "user"
    state = "active"
    
    if await user_data.get_by_email(user.email):
        raise HTTPException(409, "Email was registered")

    if len(await user_data.get_all()) == 0:
        user_type = "admin"

    ph = PasswordHasher()

    user.password = ph.hash(user.password)
    
    await user_data.create(
        user.name,
        datetime.now(timezone.utc),
        datetime.now(timezone.utc),
        state,
        user_type,
        user.email,
        user.password,
        user.lang,
        user.time_zone
    )

