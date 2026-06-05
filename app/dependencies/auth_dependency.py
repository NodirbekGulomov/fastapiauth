from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.security import verify_access_token
from app.schemas.auth_schemas import CurrentUser

security = HTTPBearer()


def get_current_user(token_data: HTTPAuthorizationCredentials = Depends(security)):
    token = token_data.credentials
    data = verify_access_token(token)
    if not data:
        raise HTTPException(status_code=401, detail="Token is not valid")
    return CurrentUser.model_validate(data)


def has_admin_role(current_user: CurrentUser = Depends(get_current_user)):
    if current_user.role not in ["ADMIN", "SUPER_ADMIN"]:
        raise HTTPException(status_code=403, detail="Access denied")
    return current_user
