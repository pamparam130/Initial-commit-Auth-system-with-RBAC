from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import UserCreate, UserUpdate, UserResponse
from app.users.service import UserService
from app.dependencies import get_current_user, require_permission

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/register", response_model=UserResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    try:
        user = UserService.create_user(db, user_data)
        return user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/me", response_model=UserResponse)
def get_me(current_user = Depends(get_current_user)):
    return current_user

@router.put("/me", response_model=UserResponse)
def update_me(
    user_data: UserUpdate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user = UserService.update_user(db, current_user.id, user_data)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.delete("/me")
def delete_me(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user = UserService.soft_delete_user(db, current_user.id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "Account soft-deleted successfully"}

@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    current_user = Depends(require_permission("users", "read")),
    db: Session = Depends(get_db)
):
    user = UserService.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user