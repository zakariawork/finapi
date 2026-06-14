from app.api import create_app


def test_health_endpoint():
    app = create_app()
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_analyze_endpoint():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/analyze",
        json={
            "text": "Bank profits rise after strong loan growth.",
            "ticker": "BANK",
        },
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["ticker"] == "BANK"
    assert data["sentiment"] in {"positive", "neutral", "negative"}
    assert data["confidence"] > 0
