from fastapi import APIRouter, HTTPException, status

from app.core.schemes.users import UserCreateScheme
from app.infostructure.dependencies.users_service import UsersServiceDep

router = APIRouter(tags=["auth"])


@router.post("/register")
async def register(user: UserCreateScheme, users_service: UsersServiceDep):

    existing_user = await users_service.get_user_by_username(user.username)

    if existing_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")

    await users_service.add_user(user)

    return {"message": f"User {user.username} registered successfully"}
