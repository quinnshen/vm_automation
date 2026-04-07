from sqlalchemy import JSON, Column, DateTime, String, Text, func

from app.db import Base


class RunRecord(Base):
    __tablename__ = "run_records"

    id = Column(String, primary_key=True, index=True)
    task_type = Column(String, nullable=False)
    source = Column(String, nullable=False)
    input_text = Column(Text, nullable=False)
    metadata = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
