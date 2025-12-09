from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from sqlalchemy.orm import Session
from app.db.repository import case as case_repo
from app.db.repository import log as log_repo
from app.core.security import get_current_user
from app.db.models import Case
from pydantic import BaseModel
from app.db.database import SessionLocal
import uuid

router = APIRouter()

class EscalationModel(BaseModel):
    escalationId: str
    reason: Optional[str] = None
    status: str
    createdAt: Optional[str] = None
    resolvedAt: Optional[str] = None

class CaseModel(BaseModel):
    caseId: str
    status: str
    confidence: float
    createdAt: str
    updatedAt: str
    handledBy: Optional[str]
    escalation: Optional[EscalationModel]

    class Config:
        orm_mode = True

@router.get("/", response_model=List[CaseModel])
def list_cases(status: Optional[str] = Query(None), confidence: Optional[float] = Query(None), escalated: bool = Query(False), db: Session = Depends(SessionLocal), user = Depends(get_current_user)):
    cases = case_repo.list_cases(db=db, status=status, confidence=confidence, escalated=escalated)
    res = []
    for c in cases:
        escalation = None
        if c.escalation_id:
            # This demo: No join; would JOIN on production
            escalation = db.execute(f"SELECT * from escalations WHERE escalation_id = '{c.escalation_id}'").fetchone()
            if escalation:
                escalation = EscalationModel(
                    escalationId=escalation[1], reason=escalation[2], status=escalation[3],
                    createdAt=escalation[4].isoformat() if escalation[4] else None, resolvedAt=escalation[5].isoformat() if escalation[5] else None
                )
        res.append(CaseModel(
            caseId=c.case_id, status=c.status, confidence=c.confidence,
            createdAt=c.created_at.isoformat(), updatedAt=c.updated_at.isoformat(),
            handledBy=c.handled_by, escalation=escalation
        ))
    return res

@router.get("/{caseId}", response_model=CaseModel)
def get_case_detail(caseId: str, db: Session = Depends(SessionLocal), user = Depends(get_current_user)):
    c = case_repo.get_case_by_id(caseId, db=db)
    if not c:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case not found")
    escalation = None
    if c.escalation_id:
        escalation = db.execute(f"SELECT * from escalations WHERE escalation_id = '{c.escalation_id}'").fetchone()
        if escalation:
            escalation = EscalationModel(
                escalationId=escalation[1], reason=escalation[2], status=escalation[3],
                createdAt=escalation[4].isoformat() if escalation[4] else None, resolvedAt=escalation[5].isoformat() if escalation[5] else None
            )
    return CaseModel(
        caseId=c.case_id, status=c.status, confidence=c.confidence,
        createdAt=c.created_at.isoformat(), updatedAt=c.updated_at.isoformat(),
        handledBy=c.handled_by, escalation=escalation
    )

class CaseCreateModel(BaseModel):
    inputData: dict

@router.post("/", status_code=201, response_model=CaseModel)
def create_case(request: CaseCreateModel, db: Session = Depends(SessionLocal), user = Depends(get_current_user)):
    # Simulate agentic extraction+decision. Real system would call agents, here we dummy.
    case_id = f"case-{uuid.uuid4().hex[:8]}"
    confidence = 0.96 if request.inputData.get("sim-normal") else 0.65  # Demo
    status = "Open" if confidence > 0.8 else "Escalated"
    c = Case(case_id=case_id, status=status, confidence=confidence, handled_by="a-processing")
    db.add(c); db.commit(); db.refresh(c)
    log_repo.create_log(case_id=c.case_id, event_type="Created", details=f"Case {case_id} ingested", actor=user.user_id, db=db)
    # Escalate if low confidence
    escalation_obj = None
    if confidence <= 0.8:
        escalation_id = f"esc-{uuid.uuid4().hex[:8]}"
        db.execute(f"INSERT INTO escalations (escalation_id, reason, status, created_at) VALUES ('{escalation_id}', 'LowConfidence', 'Pending', NOW())")
        db.execute(f"UPDATE cases SET escalation_id='{escalation_id}' WHERE case_id='{case_id}'")
        db.commit()
        escalation = db.execute(f"SELECT * from escalations WHERE escalation_id = '{escalation_id}'").fetchone()
        escalation_obj = EscalationModel(
            escalationId=escalation[1], reason=escalation[2], status=escalation[3],
            createdAt=escalation[4].isoformat() if escalation[4] else None, resolvedAt=escalation[5].isoformat() if escalation[5] else None
        )
    db.refresh(c)
    return CaseModel(
        caseId=c.case_id,
        status=c.status,
        confidence=c.confidence,
        createdAt=c.created_at.isoformat(),
        updatedAt=c.updated_at.isoformat(),
        handledBy=c.handled_by,
        escalation=escalation_obj
    )
