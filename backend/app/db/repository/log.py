from sqlalchemy.orm import Session
from app.db.models import Log

def list_case_logs(case_id: str, db: Session = None):
    from app.db.database import SessionLocal
    if db is None:
        db = SessionLocal()
    return db.query(Log).filter(Log.case_id == case_id).order_by(Log.time.desc()).all()

def create_log(case_id: str, event_type: str, details: str, actor: str = None, db: Session = None):
    from app.db.database import SessionLocal
    from datetime import datetime
    import uuid
    if db is None:
        db = SessionLocal()
    log_id = f"log-{uuid.uuid4().hex[:8]}"
    log = Log(
        log_id=log_id,
        event_type=event_type,
        time=datetime.utcnow(),
        details=details,
        case_id=case_id,
        actor=actor
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    return log
