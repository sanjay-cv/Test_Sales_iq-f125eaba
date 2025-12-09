import pytest

def auth_header(user):
    # For testing, use sub as user_id
    import jwt
    token = jwt.encode({"sub": user.user_id, "role": user.role}, "change-in-prod", algorithm="HS256")
    return {"Authorization": f"Bearer {token}"}

def test_create_case_normal(client, dummy_user):
    resp = client.post("/cases/", json={"inputData": {"sim-normal": True}}, headers=auth_header(dummy_user))
    assert resp.status_code == 201
    data = resp.json()
    assert data["status"] == "Open"
    assert data["confidence"] > 0.8
    assert not data.get("escalation")

def test_create_case_escalation(client, dummy_user):
    resp = client.post("/cases/", json={"inputData": {"sim-normal": False}}, headers=auth_header(dummy_user))
    assert resp.status_code == 201
    data = resp.json()
    assert data["status"] in ("Escalated", "Open")
    assert data["confidence"] <= 0.8
    assert data.get("escalation")

def test_list_cases(client, dummy_user):
    client.post("/cases/", json={"inputData": {"sim-normal": True}}, headers=auth_header(dummy_user))
    resp = client.get("/cases/", headers=auth_header(dummy_user))
    assert resp.status_code == 200
    arr = resp.json()
    assert isinstance(arr, list)
    assert len(arr) > 0

def test_get_case_404(client, dummy_user):
    resp = client.get("/cases/does-not-exist", headers=auth_header(dummy_user))
    assert resp.status_code == 404
