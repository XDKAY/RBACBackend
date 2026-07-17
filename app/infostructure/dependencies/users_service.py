from typing import Annotated

from fastapi import Depends

from app.core.repositories.users import SQLUserRepository
from app.core.services.users import UsersService
from .database_session import DatabaseSessionDep


async def get_users_service(session: DatabaseSessionDep) -> UsersService:
    return UsersService(SQLUserRepository(session))


UsersServiceDep = Annotated[UsersService, Depends(get_users_service)]
