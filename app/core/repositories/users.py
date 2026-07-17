from uuid import UUID
from typing import Optional
from abc import ABC, abstractmethod


from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert, select

from app.core.schemes.users import (
    UserORMScheme,
    UserDTO
)
from app.infostructure.db.models.users import Users


class AbstractUserRepository(ABC):

    model = None

    @abstractmethod
    async def add_user(self, user: UserDTO):
        pass

    @abstractmethod
    async def get_user_by_id(self, user_id: UUID) -> Optional[UserORMScheme]:
        pass

    @abstractmethod
    async def get_user_by_username(self, username: str) -> Optional[UserORMScheme]:
        pass


class SQLUserRepository(AbstractUserRepository):

    model = Users

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add_user(self, user: UserDTO):
        stmt = insert(self.model).values(**user.model_dump())

        await self._session.execute(stmt)
        await self._session.commit()

    async def get_user_by_id(self, user_id: UUID) -> Optional[UserORMScheme]:
        query = select(self.model).filter(self.model.id == user_id)

        result = await self._session.execute(query)

        user = result.scalar_one_or_none()

        if not user:
            return None

        return UserORMScheme.model_validate(user)

    async def get_user_by_username(self, username: str) -> Optional[UserORMScheme]:
        query = select(self.model).filter(self.model.username == username)

        result = await self._session.execute(query)

        user = result.scalar_one_or_none()

        if not user:
            return None

        return UserORMScheme.model_validate(user)
