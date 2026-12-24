from app.main import create_app


def client():
    return create_app().test_client()


def test_index_returns_service_name():
    res = client().get("/")
    assert res.status_code == 200
    assert res.get_json()["service"] == "devops-demo"


def test_health_is_ok():
    res = client().get("/health")
    body = res.get_json()
    assert res.status_code == 200
    assert body["status"] == "ok"
    assert body["uptime_seconds"] >= 0
