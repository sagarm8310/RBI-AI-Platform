from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "RBI AI Platform",
        "version": "1.0.0"
    }