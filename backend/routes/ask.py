from fastapi import APIRouter
from backend.models.schema import Question
from backend.services.agent_pipeline import run_pipeline

router = APIRouter()

@router.post("/ask")
def ask_question(q: Question):
    result = run_pipeline(q.question, q.marks)
    return {"answer": result}