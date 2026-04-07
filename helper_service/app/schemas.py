from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field


class AIProcessRequest(BaseModel):
    task_type: str = Field(..., min_length=1)
    source: str = Field(..., min_length=1)
    input_text: str = Field(..., min_length=1)
    metadata: dict[str, Any] | None = None


class ActionItem(BaseModel):
    task: str
    owner: str
    deadline: str


class StructuredOutput(BaseModel):
    title: str
    summary: str
    action_items: list[ActionItem]


class AIProcessResponse(BaseModel):
    success: bool
    run_id: UUID
    structured_output: StructuredOutput
    needs_review: bool
