from main import app


def test_home_endpoint():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()
    assert data["application_status"] == "Healthy"


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "Healthy"


def test_version_endpoint():
    client = app.test_client()
    response = client.get("/version")

    assert response.status_code == 200
    assert response.get_json()["version"] == "1.0.0"
