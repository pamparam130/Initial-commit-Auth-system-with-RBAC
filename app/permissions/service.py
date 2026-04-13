from sqlalchemy.orm import Session
from app.permissions.models import Role, Permission
from app.models import User

class PermissionService:
    @staticmethod
    def get_user_permissions(db: Session, user_id: int):
        user = db.query(User).filter(User.id == user_id, User.is_active == True).first()
        if not user:
            return []
        
        permissions = set()
        for role in user.roles:
            for perm in role.permissions:
                permissions.add((perm.resource, perm.action))
        return permissions
    
    @staticmethod
    def create_permission(db: Session, resource: str, action: str):
        existing = db.query(Permission).filter(
            Permission.resource == resource,
            Permission.action == action
        ).first()
        if existing:
            return existing
        
        perm = Permission(resource=resource, action=action)
        db.add(perm)
        db.commit()
        db.refresh(perm)
        return perm
    
    @staticmethod
    def create_role(db: Session, name: str, description: str, permission_ids: list):
        role = Role(name=name, description=description)
        db.add(role)
        db.commit()
        
        if permission_ids:
            perms = db.query(Permission).filter(Permission.id.in_(permission_ids)).all()
            role.permissions = perms
            db.commit()
        
        db.refresh(role)
        return role
    
    @staticmethod
    def assign_role_to_user(db: Session, user_id: int, role_id: int):
        user = db.query(User).filter(User.id == user_id, User.is_active == True).first()
        role = db.query(Role).filter(Role.id == role_id).first()
        
        if not user or not role:
            return None
        
        if role not in user.roles:
            user.roles.append(role)
            db.commit()
        return user