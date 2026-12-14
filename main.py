from fastapi import FastAPI
from app.routers import auth
from app.database import base
from app.database import database
from fastapi import Depends
from app.core.dependencies import get_current_user
from app.models.user import User

app = FastAPI()

app.include_router(auth.router, prefix="/auth")

base.Base.metadata.create_all(bind=database.engine)

@app.get("/")
def home(department: str):
    return {"department": department}

@app.get("/health")
def health():
    return "okay"

@app.get("/profile")
def profile(current_user: User = Depends(get_current_user)):
    return {
        "user_id": current_user.user_id,
        "username": current_user.username
    }
@app.get("/debug/routes")
def debug_routes():
    return {
        "paths": list(app.openapi()["paths"].keys())
    }