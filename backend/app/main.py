import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.app.core.config import get_settings
from backend.app.core.logging_config import configure_logging


settings = get_settings()

configure_logging()

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("RetailFlow AI application started")

    yield

    logger.info("RetailFlow AI application stopped")


app = FastAPI(
    title=settings.app_name,
    description="Autonomous Supply Chain Intelligence Platform",
    version=settings.app_version,
    lifespan=lifespan
)


@app.get("/")
def home():

    return {
        "message": f"Welcome to {settings.app_name}"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version
    }
