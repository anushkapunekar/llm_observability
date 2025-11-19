from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TraceCreate(BaseModel):
    agent_name: str
    model_name: str
    prompt_version: str
    input_preview: str
    output_preview: str
    success: bool = True
    error_type: Optional[str] = None
    latency_ms: float
    prompt_tokens: Optional[int] = None
    completion_tokens: Optional[int] = None
    total_tokens: Optional[int] = None
    cost_usd: Optional[float] = None
    user_rating: Optional[int] = None

class TraceOut(TraceCreate):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
