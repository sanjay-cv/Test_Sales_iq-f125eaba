from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.repository.log import list_case_logs
from app.db.models import Log
from app.db.database import SessionLocal
from pydantic import BaseModel

router = APIRouter()

class LogModel(BaseModel):
    logId: str
    eventType: str
    time: str
    details: str
    caseId: str = None
    actor: str = None

@router.get("/", response_model=list[LogModel])
def list_logs(caseId: str = Query(None), db: Session = Depends(SessionLocal), user = Depends(get_current_user)):
    logs = []
    if caseId:
        logs = list_case_logs(case_id=caseId, db=db)
    else:
        logs = db.query(Log).order_by(Log.time.desc()).limit(100).all()
    return [
        LogModel(
            logId=log.log_id,
            eventType=log.event_type,
            time=log.time.isoformat(),
            details=log.details,
            caseId=log.case_id,
            actor=log.actor,
        ) for log in logs
    ]
