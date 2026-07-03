from fastapi import FastAPI

from backend.app.api.health import router as health_router
from backend.app.api.upload import router as upload_router

app = FastAPI(
    title="RBI AI Platform",
    version="1.0.0"
)

# Register Routers
app.include_router(health_router)
app.include_router(upload_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to RBI AI Platform"
    }