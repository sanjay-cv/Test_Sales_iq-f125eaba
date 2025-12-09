from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.db.models import Case

def get_case_by_id(case_id: str, db: Session = None):
    from app.db.database import SessionLocal
    if db is None:
        db = SessionLocal()
    return db.query(Case).filter(Case.case_id == case_id).first()

def list_cases(db: Session = None, status: str = None, confidence: float = None, escalated: bool = False):
    from app.db.database import SessionLocal
    if db is None:
        db = SessionLocal()
    q = db.query(Case)
    if status:
        q = q.filter(Case.status == status)
    if confidence is not None:
        q = q.filter(Case.confidence <= confidence)
    if escalated:
        q = q.filter(Case.escalation_id.isnot(None))
    return q.order_by(Case.created_at.desc()).all()
