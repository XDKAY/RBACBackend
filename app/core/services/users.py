from uuid import UUID
from typing import Optional

from app.core.repositories.users import AbstractUserRepository
from app.core.schemes.users import (
    UserCreateScheme,
    UserORMScheme,
    UserDTO,
)

class UsersService:
    def __init__(self, user_repo: AbstractUserRepository) -> None:
        self._user_repo = user_repo

    async def add_user(self, user: UserCreateScheme):

        user_dto = UserDTO.from_create_scheme(user)

        await self._user_repo.add_user(user_dto)

    async def get_user_by_id(self, user_id: UUID) -> Optional[UserORMScheme]:
        user = await self._user_repo.get_user_by_id(user_id)
        return user

    async def get_user_by_username(self, username: str) -> Optional[UserORMScheme]:
        user = await self._user_repo.get_user_by_username(username)
        return user
