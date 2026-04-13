from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import PermissionCreate, RoleCreate, AssignRoleRequest
from app.permissions.service import PermissionService
from app.dependencies import require_permission, get_current_user

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.post("/permissions")
def create_permission(
    perm_data: PermissionCreate,
    current_user = Depends(require_permission("permissions", "create")),
    db: Session = Depends(get_db)
):
    perm = PermissionService.create_permission(db, perm_data.resource, perm_data.action)
    return perm

@router.post("/roles")
def create_role(
    role_data: RoleCreate,
    current_user = Depends(require_permission("roles", "create")),
    db: Session = Depends(get_db)
):
    role = PermissionService.create_role(
        db, role_data.name, role_data.description, role_data.permission_ids
    )
    return role

@router.post("/assign-role")
def assign_role(
    request: AssignRoleRequest,
    current_user = Depends(require_permission("roles", "assign")),
    db: Session = Depends(get_db)
):
    result = PermissionService.assign_role_to_user(db, request.user_id, request.role_id)
    if not result:
        raise HTTPException(status_code=404, detail="User or role not found")
    return {"message": "Role assigned successfully"}

@router.get("/my-permissions")
def get_my_permissions(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    perms = PermissionService.get_user_permissions(db, current_user.id)
    return {"permissions": [{"resource": r, "action": a} for r, a in perms]}