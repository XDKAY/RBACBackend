from fastapi import HTTPException, status

from app.core.security.hashing import verify_password
from app.core.services.users import UsersService
from app.core.schemes.users import UserORMScheme


async def auth_user(username: str, password: str, users_service: UsersService) -> UserORMScheme:
    user = await users_service.get_user_by_username(username)

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")

    if not verify_password(password, user.password):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Invalid password")

    return user
