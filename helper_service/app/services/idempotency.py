import hashlib

from app.schemas import AIProcessRequest


def build_idempotency_key(payload: AIProcessRequest) -> str:
    raw_value = f"{payload.task_type}:{payload.source}:{payload.input_text}"
    return hashlib.sha256(raw_value.encode("utf-8")).hexdigest()
