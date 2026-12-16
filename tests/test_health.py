"""Health and static entry-point tests."""


def test_health_returns_ok(client) -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "app": "Random Quote Generator",
        "version": "1.0.0",
    }


def test_root_serves_frontend(client) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Random Quote Generator" in response.text
    assert "/static/js/app.js" in response.text
