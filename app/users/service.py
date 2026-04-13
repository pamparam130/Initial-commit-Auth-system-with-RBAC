from sqlalchemy.orm import Session
from sqlalchemy import update
from app.models import User, Role
from app.schemas import UserCreate, UserUpdate
from app.auth.password_handler import hash_password, verify_password
from datetime import datetime

class UserService:
    @staticmethod
    def create_user(db: Session, user_data: UserCreate):
        if user_data.password != user_data.confirm_password:
            raise ValueError("Passwords do not match")
        
        existing = db.query(User).filter(User.email == user_data.email).first()
        if existing:
            raise ValueError("Email already registered")
        
        user = User(
            email=user_data.email,
            password_hash=hash_password(user_data.password),
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            middle_name=user_data.middle_name,
            is_active=True
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def update_user(db: Session, user_id: int, user_data: UserUpdate):
        user = db.query(User).filter(User.id == user_id, User.is_active == True).first()
        if not user:
            return None
        
        update_data = user_data.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(user, key, value)
        user.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def soft_delete_user(db: Session, user_id: int):
        user = db.query(User).filter(User.id == user_id, User.is_active == True).first()
        if not user:
            return None
        user.is_active = False
        db.commit()
        return user
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: int):
        return db.query(User).filter(User.id == user_id, User.is_active == True).first()