from fastapi import APIRouter, Depends
from app.dependencies import require_permission

router = APIRouter(prefix="/resources", tags=["Mock Resources"])

@router.get("/documents")
def get_documents(current_user = Depends(require_permission("documents", "read"))):
    return [
        {"id": 1, "title": "Document 1", "content": "Secret content"},
        {"id": 2, "title": "Document 2", "content": "More secrets"}
    ]

@router.post("/documents")
def create_document(current_user = Depends(require_permission("documents", "create"))):
    return {"message": "Document created successfully"}

@router.get("/reports")
def get_reports(current_user = Depends(require_permission("reports", "read"))):
    return [
        {"id": 1, "name": "Sales Report", "data": "Q4 results"},
        {"id": 2, "name": "User Report", "data": "Active users"}
    ]