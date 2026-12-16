from fastapi.testclient import TestClient

import app.main as main
from app.main import app

client = TestClient(app)


def setup_function() -> None:
    main._score = 0


def test_homepage() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "Agentic Web Game" in response.text


def test_health() -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_increment_score() -> None:
    assert client.get("/api/score").json() == {"score": 0}

    first = client.post("/api/score/increment")
    second = client.post("/api/score/increment")

    assert first.json() == {"score": 1}
    assert second.json() == {"score": 2}
