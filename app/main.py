from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title="FinPilot API",
    version="1.0.0",
    description="AI Personal Finance Copilot"
)


@app.get("/")
def home():
    return {
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "debug": settings.DEBUG,
    }