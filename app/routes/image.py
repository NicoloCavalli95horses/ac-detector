from fastapi import APIRouter, Depends
from app.services.prediction_service import PredictionService
from app.dependencies import get_prediction_service

router = APIRouter(prefix="/api/image", tags=['images'])

@router.get("/")
def predictImage(
  service: PredictionService = Depends(get_prediction_service)
):
  return service.predict("tests/training/auth/img2.png")

