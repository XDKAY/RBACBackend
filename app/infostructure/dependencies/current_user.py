from typing import Annotated
from fastapi import Depends

from app.core.schemes.users import UserORMScheme
from app.infostructure.authentication.current_user import get_current_user


GetCurrentUserDep = Annotated[UserORMScheme, Depends(get_current_user)]
