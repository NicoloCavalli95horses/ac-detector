# Contains shared dependencies like database sessions
from app.services.prediction_service import PredictionService

service = PredictionService()

def get_prediction_service():
    return service