from fastapi import APIRouter, Depends, HTTPException, status
from app.core.security import get_current_user
from app.db.models import User
from app.db.database import SessionLocal
from pydantic import BaseModel
from sqlalchemy.orm import Session
import uuid

router = APIRouter()

class UserModel(BaseModel):
    userId: str
    name: str
    role: str
    email: str
    class Config:
        orm_mode = True

@router.get("/", response_model=list[UserModel])
def list_users(db: Session = Depends(SessionLocal), user = Depends(get_current_user)):
    if user.role not in ("OperationsManager", "ComplianceOfficer"):
        raise HTTPException(status_code=403, detail="Forbidden")
    users = db.query(User).all()
    return [UserModel(userId=x.user_id, name=x.name, role=x.role, email=x.email) for x in users]

class UserCreateModel(BaseModel):
    name: str
    role: str
    email: str

@router.post("/", response_model=UserModel, status_code=201)
def create_user(request: UserCreateModel, db: Session = Depends(SessionLocal), user = Depends(get_current_user)):
    if user.role != "OperationsManager":
        raise HTTPException(status_code=403, detail="Forbidden")
    user_id = f"user-{uuid.uuid4().hex[:8]}"
    new_user = User(user_id=user_id, name=request.name, role=request.role, email=request.email)
    db.add(new_user); db.commit(); db.refresh(new_user)
    return UserModel(userId=new_user.user_id, name=new_user.name, role=new_user.role, email=new_user.email)
