from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def root():
    return {
        "message": "Welcome to Portfolio AI Agent"
    }


@router.get("/health")
def health():
    return {
        "status": "healthy"
    }