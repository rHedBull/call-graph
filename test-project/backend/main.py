from fastapi import FastAPI
from backend.api.routes import router as api_router
from backend.config.settings import get_settings
from backend.config.database import init_db

app = FastAPI(title="TaskFlow API")

@app.on_event("startup")
async def startup():
    settings = get_settings()
    await init_db(settings.database_url)

app.include_router(api_router, prefix="/api/v1")
