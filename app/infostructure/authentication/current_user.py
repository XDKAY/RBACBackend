from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from uuid import UUID

from app.core.schemes.users import UserORMScheme
from app.core.security.token import decode_token
from app.infostructure.dependencies.users_service import UsersServiceDep


scheme = OAuth2PasswordBearer(tokenUrl="/login")

async def get_current_user(users_service: UsersServiceDep, token: str = Depends(scheme)) -> UserORMScheme:
    payload = decode_token(token)

    user_id = UUID(payload["sub"])
    user = await users_service.get_user_by_id(user_id)

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    return user
