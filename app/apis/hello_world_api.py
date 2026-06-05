from fastapi import APIRouter

router = APIRouter()


@router.get("/hello")
def hello_world():
    return {"message": "Hello World!"}


@router.get("/")
def handle_root():
    return {"name": "Fastapi auth learning backend app", "version": "1.0"}
