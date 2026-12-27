from pathlib import Path

from fastapi.testclient import TestClient

from src.fastapi_app import app

client = TestClient(app)

_VERSION = (Path(__file__).resolve().parent.parent / "VERSION").read_text(
    encoding="utf-8"
).strip()


def test_hello():
    response = client.get("/hello")
    assert response.status_code == 200
    data = response.json()
    assert data == {"message": "Hello, world!"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data == {"status": "ok"}


def test_status():
    response = client.get("/status")
    assert response.status_code == 200
    data = response.json()
    assert data == {"version": _VERSION}


def test_metrics():
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.json()
    assert data == {
        "endpoint": "/metrics",
        "method": "GET",
        "status": "healthy",
    }


def test_version():
    response = client.get("/version")
    assert response.status_code == 200
    data = response.json()
    assert data == {"version": _VERSION}


def test_app_info():
    response = client.get("/app-info")
    assert response.status_code == 200
    data = response.json()
    assert data == {"name": "sentinel-foundry-144", "version": _VERSION}
