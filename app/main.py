from fastapi import FastAPI

from app.apis.hello_world_api import router as hello_world_router
from app.apis.auth_api import router as auth_router
from app.apis.users_api import router as user_api_router
from app.db import Base, engine
from app.db.init_rbac import init_admin_users

Base.metadata.create_all(engine)
init_admin_users()

app = FastAPI()
app.include_router(hello_world_router)
app.include_router(auth_router)
app.include_router(user_api_router)
