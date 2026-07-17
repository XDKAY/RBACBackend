from uuid import UUID, uuid4

from sqlalchemy.orm import Mapped, mapped_column

from app.core.settings.roles import UserRole
from app.infostructure.db.base import Base



class Users(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    username: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] = mapped_column()
    role: Mapped[UserRole] = mapped_column(default=UserRole.user)
