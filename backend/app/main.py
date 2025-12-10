from fastapi import Depends, FastAPI

from app.core.config import Settings, get_settings

app = FastAPI(title="Creator Radar API")


@app.get("/health")
def health_check(settings: Settings = Depends(get_settings)):
    return {
        "status": "ok",
        "app_name": settings.app_name,
        "environment": settings.app_env,
        "youtube_key_configured": bool(settings.youtube_api_key),
    }
