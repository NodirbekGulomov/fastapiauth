from fastapi import APIRouter, Depends

from app.dependencies.auth_dependency import has_admin_role
from app.dependencies.db_dependency import get_db
from app.schemas.auth_schemas import UserResponse
from app.services import user_service

router = APIRouter()


@router.get("/admin/users", response_model=list[UserResponse])
def get_all_users(db=Depends(get_db), user=Depends(has_admin_role)):
    return user_service.get_all_users(db)
