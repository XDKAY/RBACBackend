from fastapi import APIRouter
from app.infostructure.dependencies.current_user import GetCurrentUserDep


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me")
async def get_me(current_user: GetCurrentUserDep):
    return current_user.model_dump(exclude={"password"})
