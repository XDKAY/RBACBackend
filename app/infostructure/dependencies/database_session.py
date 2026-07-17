from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infostructure.db.database import get_db_session


DatabaseSessionDep = Annotated[AsyncSession, Depends(get_db_session)]
