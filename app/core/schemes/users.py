from uuid import UUID
from typing import Annotated
from pydantic import BaseModel, Field, ConfigDict

from app.core.settings.roles import UserRole
from app.core.security.hashing import hash_password


__all__ = ["UserCreateScheme", "UserDBScheme", "UserORMScheme"]


class UserBaseScheme(BaseModel):
    username: Annotated[str, Field(min_length=3, max_length=25)]
    password: Annotated[str, Field(min_length=12)]


class UserCreateScheme(UserBaseScheme):
    ...


class UserDTO(UserBaseScheme):
    @classmethod
    def from_create_scheme(cls, scheme: UserCreateScheme):
        return cls(
            username=scheme.username,
            password=hash_password(scheme.password),
        )


class UserORMScheme(UserBaseScheme):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    role: UserRole
