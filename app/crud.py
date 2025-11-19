from sqlalchemy.orm import Session
from . import models, schemas
from typing import List, Optional
from datetime import datetime

def create_trace(db: Session, trace: schemas.TraceCreate) -> models.Trace:
    db_trace = models.Trace(**trace.dict())
    db.add(db_trace)
    db.commit()
    db.refresh(db_trace)
    return db_trace

def get_traces(
    db: Session,
    agent_name: Optional[str] = None,
    limit: int = 100,
) -> List[models.Trace]:
    q = db.query(models.Trace).order_by(models.Trace.created_at.desc())
    if agent_name:
        q = q.filter(models.Trace.agent_name == agent_name)
    return q.limit(limit).all()

def get_metrics(db: Session):
    from sqlalchemy import func
    Trace = models.Trace
    total = db.query(func.count(Trace.id)).scalar()
    success = db.query(func.count(Trace.id)).filter(Trace.success == True).scalar()
    avg_latency = db.query(func.avg(Trace.latency_ms)).scalar()
    return {
        "total_requests": total or 0,
        "success_rate": (success / total) if total else 0.0,
        "avg_latency_ms": avg_latency or 0.0,
    }
