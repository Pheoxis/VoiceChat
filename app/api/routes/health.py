"""Health-check and root API endpoints."""

from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check() -> dict[str, str]:
    """Return service health status."""
    settings = get_settings()
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version,
    }


@router.get("/")
async def root() -> dict[str, str]:
    """Return a minimal service identity payload."""
    settings = get_settings()
    return {
        "service": settings.app_name,
        "version": settings.app_version,
        "message": "Voice AI assistant foundation is running",
    }
