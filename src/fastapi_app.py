from pathlib import Path

from fastapi import FastAPI

app = FastAPI()

_VERSION_FILE = Path(__file__).resolve().parent.parent / "VERSION"


def _read_version() -> str:
    return _VERSION_FILE.read_text(encoding="utf-8").strip()


@app.get("/hello")
async def hello():
    return {"message": "Hello, world!"}


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/status")
async def status():
    return {"version": _read_version()}


@app.get("/metrics")
async def metrics():
    return {
        "endpoint": "/metrics",
        "method": "GET",
        "status": "healthy",
    }


@app.get("/version")
async def version():
    return {"version": _read_version()}


@app.get("/app-info")
async def app_info():
    return {"name": "sentinel-foundry-144", "version": _read_version()}
