import pytest

def auth_header(user):
    import jwt
    token = jwt.encode({"sub": user.user_id, "role": user.role}, "change-in-prod", algorithm="HS256")
    return {"Authorization": f"Bearer {token}"}

def test_list_escalations(client, dummy_user):
    resp = client.get("/escalations/", headers=auth_header(dummy_user))
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)

def test_escalation_lifecycle(client, dummy_user, db_session):
    # Insert a pending escalation
    from app.db.models import Escalation
    esc_id = f"esc-test1"
    esc = Escalation(escalation_id=esc_id, reason="UnitTest", status="Pending")
    db_session.add(esc); db_session.commit(); db_session.refresh(esc)
    # Resolve
    resp = client.post(f"/escalations/{esc_id}/resolve", headers=auth_header(dummy_user))
    assert resp.status_code == 204
    db_session.refresh(esc)
    assert esc.status == "Resolved"

    # Double-resolve => 409
    resp2 = client.post(f"/escalations/{esc_id}/resolve", headers=auth_header(dummy_user))
    assert resp2.status_code == 409
