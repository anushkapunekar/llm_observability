from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean
from datetime import datetime
from .database import Base

class Trace(Base):
    __tablename__ = "traces"

    id = Column(Integer, primary_key=True, index=True)
    agent_name = Column(String, index=True)
    model_name = Column(String, index=True)
    prompt_version = Column(String, index=True)

    input_preview = Column(Text)
    output_preview = Column(Text)

    success = Column(Boolean, default=True)
    error_type = Column(String, nullable=True)

    latency_ms = Column(Float)
    prompt_tokens = Column(Integer, nullable=True)
    completion_tokens = Column(Integer, nullable=True)
    total_tokens = Column(Integer, nullable=True)
    cost_usd = Column(Float, nullable=True)

    user_rating = Column(Integer, nullable=True)  # 1–5
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
