from fastapi import FastAPI
from pydantic import BaseModel
from app.rag import retrieve_runbook

app = FastAPI(title="Ops Copilot RAG", version="1.0.0")

class IncidentRequest(BaseModel):
    service: str
    log: str

@app.get("/health")
def health():
    return {"status": "ok", "service": "ops-copilot-rag"}

@app.post("/analyze")
def analyze_incident(req: IncidentRequest):
    result = retrieve_runbook(req.log)
    return {"service": req.service, **result}
