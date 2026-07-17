from functools import wraps
from fastapi import HTTPException, status

from app.core.settings.roles import UserRole

class PermissionChecker:
    def __init__(self, *roles) -> None:
        self._roles: tuple[str] = roles

    def __call__(self, func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            user = kwargs.get("current_user")

            if not user:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User not authenticated")

            if user.role == UserRole.admin:
                return await func(*args, **kwargs)

            if not any(role == user.role for role in self._roles):
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User does not have the required role")

            return await func(*args, **kwargs)

        return wrapper
