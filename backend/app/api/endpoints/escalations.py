from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.models import Escalation
from app.db.database import SessionLocal

from pydantic import BaseModel

router = APIRouter()

class EscalationModel(BaseModel):
    escalationId: str
    reason: str
    status: str
    createdAt: str
    resolvedAt: str = None
    class Config:
        orm_mode = True

@router.get("/", response_model=list[EscalationModel])
def list_escalations(db: Session = Depends(SessionLocal), user = Depends(get_current_user)):
    res = db.query(Escalation).order_by(Escalation.created_at.desc()).all()
    return [EscalationModel(
        escalationId=x.escalation_id,
        reason=x.reason,
        status=x.status,
        createdAt=x.created_at.isoformat(),
        resolvedAt=x.resolved_at.isoformat() if x.resolved_at else None
    ) for x in res]

@router.post("/{escalationId}/resolve", status_code=204)
def resolve_escalation(escalationId: str, db: Session = Depends(SessionLocal), user = Depends(get_current_user)):
    es = db.query(Escalation).filter(Escalation.escalation_id == escalationId).first()
    if not es:
        raise HTTPException(status_code=404, detail="Escalation not found")
    if es.status != "Pending":
        raise HTTPException(status_code=409, detail="Escalation already resolved")
    from datetime import datetime
    es.status = "Resolved"
    es.resolved_at = datetime.utcnow()
    db.commit()
    return
