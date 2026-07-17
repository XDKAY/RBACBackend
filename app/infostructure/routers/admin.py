from fastapi import APIRouter
from app.infostructure.dependencies.current_user import GetCurrentUserDep
from app.core.utils.permission_checker import PermissionChecker


router = APIRouter(prefix="/admin", tags=["admin"])


@router.post("/")
@PermissionChecker("admin")
async def create_item(current_user: GetCurrentUserDep):
    return {"message": "item created"}
