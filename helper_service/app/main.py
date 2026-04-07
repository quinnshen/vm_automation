from fastapi import FastAPI

from app.routes.ai_tasks import router as ai_tasks_router
from app.routes.health import router as health_router


app = FastAPI(title="AI Automation Demo Helper Service", version="0.1.0")

app.include_router(health_router)
app.include_router(ai_tasks_router)
