import os

from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()


class Settings(BaseModel):
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@postgres:5432/ai_automation_demo",
    )
    llm_provider: str = os.getenv("LLM_PROVIDER", "mock")
    dashscope_api_key: str = os.getenv("DASHSCOPE_API_KEY", "")
    dashscope_model: str = os.getenv("DASHSCOPE_MODEL", "qwen-max")
    dashscope_base_url: str = os.getenv("DASHSCOPE_BASE_URL", "")


settings = Settings()
