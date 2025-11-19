from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="LLM Observability Dashboard")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/traces", response_model=schemas.TraceOut)
def create_trace(trace: schemas.TraceCreate, db: Session = Depends(get_db)):
    return crud.create_trace(db, trace)

@app.get("/traces", response_model=list[schemas.TraceOut])
def read_traces(agent_name: str | None = None, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_traces(db, agent_name=agent_name, limit=limit)

@app.get("/metrics")
def read_metrics(db: Session = Depends(get_db)):
    return crud.get_metrics(db)
