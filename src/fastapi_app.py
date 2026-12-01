from fastapi import FastAPI

app = FastAPI()


@app.get("/hello")
async def hello():
    return {"message": "Hello, world!"}


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/status")
async def status():
    return {"version": "1.1.0"}


@app.get("/metrics")
async def metrics():
    return {
        "endpoint": "/metrics",
        "method": "GET",
        "status": "healthy",
    }


@app.get("/version")
async def version():
    return {"version": "1.3.0"}
