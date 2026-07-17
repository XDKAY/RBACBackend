from fastapi import APIRouter, HTTPException, status, Depends, Response, Cookie
from fastapi.security import OAuth2PasswordRequestForm

from app.core.schemes.users import UserCreateScheme
from app.core.schemes.token import TokenScheme
from app.core.security.token import generate_token, decode_token
from app.infostructure.dependencies.users_service import UsersServiceDep
from app.infostructure.authentication.auth import auth_user

router = APIRouter(tags=["auth"])


@router.post("/register")
async def register(user: UserCreateScheme, users_service: UsersServiceDep):

    existing_user = await users_service.get_user_by_username(user.username)

    if existing_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")

    await users_service.add_user(user)

    return {"message": f"User {user.username} registered successfully"}


@router.post("/login", response_model=TokenScheme)
async def login(
    users_service: UsersServiceDep,
    response: Response,
    form_data: OAuth2PasswordRequestForm = Depends(),
):
    user = await auth_user(form_data.username, form_data.password, users_service)

    access_token = generate_token(user.id, "access")
    refresh_token = generate_token(user.id, "refresh")

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        samesite="strict",
        secure=True,
    )

    return TokenScheme(access_token=access_token, token_type="bearer")


@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie("refresh_token")
    return {"message": "Logged out successfully"}


@router.post("/refresh", response_model=TokenScheme)
async def refresh(refresh_token: str = Cookie(default=None)):

    if not refresh_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token not provided")

    payload = decode_token(refresh_token)

    if payload["token_type"] != "refresh":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type")

    new_access_token = generate_token(payload["user_id"], "access")

    return TokenScheme(access_token=new_access_token, token_type="bearer")
