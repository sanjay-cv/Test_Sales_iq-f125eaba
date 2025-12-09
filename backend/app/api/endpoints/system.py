from fastapi import APIRouter, Depends, HTTPException, status
from app.core.security import get_current_user
from loguru import logger
import threading

router = APIRouter()

KILL_SWITCH_STATE = {"enabled": False, "reason": None}
LOCK = threading.Lock()

@router.get("/status")
def system_status(user = Depends(get_current_user)):
    return {
        "system": "ok",
        "neo4j_connected": True,
        "kill_switch": KILL_SWITCH_STATE,
        # Extend with health check for adapters, queues, etc.
    }

@router.post("/kill-switch")
def trigger_kill_switch(reason: str, user = Depends(get_current_user)):
    if user.role != "OperationsManager":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient permission for kill switch.")
    with LOCK:
        KILL_SWITCH_STATE["enabled"] = True
        KILL_SWITCH_STATE["reason"] = reason
        logger.error(f"KILL SWITCH ACTIVATED by {user.user_id}: {reason}")
    return {"ok": True, "kill_switch": KILL_SWITCH_STATE}
