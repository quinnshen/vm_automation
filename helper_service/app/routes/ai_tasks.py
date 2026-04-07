from fastapi import APIRouter, HTTPException

from app.schemas import AIProcessRequest, AIProcessResponse
from app.services.ai_client import generate_response


router = APIRouter(prefix="/api/ai", tags=["ai"])


@router.post("/process", response_model=AIProcessResponse)
def process_ai_task(payload: AIProcessRequest) -> AIProcessResponse:
    try:
        return generate_response(payload)
    except ValueError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="LLM request failed.") from exc
