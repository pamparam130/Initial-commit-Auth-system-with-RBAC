from fastapi import FastAPI
from app.auth import router as auth_router
from app.users import router as users_router
from app.permissions import router as permissions_router
from app.mock_resources import router as resources_router

app = FastAPI(title="Auth System", version="1.0")

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(permissions_router)
app.include_router(resources_router)

@app.get("/")
def root():
    return {"message": "Authentication System API"}