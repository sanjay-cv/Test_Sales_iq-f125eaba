def auth_header(user):
    import jwt
    token = jwt.encode({"sub": user.user_id, "role": user.role}, "change-in-prod", algorithm="HS256")
    return {"Authorization": f"Bearer {token}"}

def test_system_status(client, dummy_user):
    resp = client.get("/system/status", headers=auth_header(dummy_user))
    assert resp.status_code == 200
    data = resp.json()
    assert data["kill_switch"]["enabled"] is False
    assert data["neo4j_connected"] is True

def test_kill_switch(client, dummy_user):
    # Only ops manager
    payload = {"reason": "UnitTest Failover"}
    resp = client.post("/system/kill-switch?reason=UnitTestFail", headers=auth_header(dummy_user))
    assert resp.status_code == 200
    assert resp.json()["kill_switch"]["enabled"] is True
