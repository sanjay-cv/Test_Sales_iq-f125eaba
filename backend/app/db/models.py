from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(64), unique=True, nullable=False, index=True)
    name = Column(String(128), nullable=True)
    role = Column(String(32), nullable=False)
    email = Column(String(128), unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)

class Case(Base):
    __tablename__ = "cases"
    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(String(64), unique=True, nullable=False, index=True)
    status = Column(String(32), nullable=False)
    confidence = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)
    handled_by = Column(String(64), nullable=True)
    escalation_id = Column(String(64), nullable=True)

class Escalation(Base):
    __tablename__ = "escalations"
    id = Column(Integer, primary_key=True, index=True)
    escalation_id = Column(String(64), unique=True, nullable=False, index=True)
    reason = Column(String(256), nullable=True)
    status = Column(String(32), default="Pending")
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    resolved_at = Column(DateTime(timezone=True), nullable=True)

class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True, index=True)
    log_id = Column(String(64), unique=True, nullable=False, index=True)
    event_type = Column(String(64), nullable=False)
    time = Column(DateTime(timezone=True), default=datetime.utcnow)
    details = Column(Text, nullable=False)
    case_id = Column(String(64), ForeignKey("cases.case_id"), nullable=True)
    actor = Column(String(64), nullable=True)
