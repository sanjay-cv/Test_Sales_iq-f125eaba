from sqlalchemy.orm import Session
from app.db.models import User

def get_user_by_user_id(user_id: str, db: Session = None):
    from app.db.database import SessionLocal
    if db is None:
        db = SessionLocal()
    return db.query(User).filter(User.user_id == user_id).first()
