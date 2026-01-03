from fastapi import APIRouter
from app.services.metrics_engine import evaluate_predictions

router = APIRouter()

@router.get("/evaluate")
def evaluate_stub():
    # stubbed evaluation
    return evaluate_predictions([], [])
