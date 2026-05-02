from fastapi import FastAPI

from app.api.routers import health
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description=settings.DESCRIPTION,
)

app.include_router(health, prefix="/api/v1")


@app.get("/", tags=["Root"])
async def read_root() -> dict[str, str]:
    return {"message": "Bienvenido al backend de FastAPI"}
