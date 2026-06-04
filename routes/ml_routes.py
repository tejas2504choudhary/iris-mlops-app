from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.database import get_db
from models.schemas import PredictionInput, PredictionResponse
from ml.lifecycle import ml_model
from monitoring.metrics import MODEL_TRAINING, PREDICTION_COUNT

router = APIRouter(tags=["ML"])

@router.post("/predict", response_model=PredictionResponse)
def predict(data: PredictionInput):
    species, probability = ml_model.predict(
        data.sepal_length, data.sepal_width, data.petal_length, data.petal_width
    )
    
    if species is None:
        raise HTTPException(status_code=400, detail=probability)
    
    PREDICTION_COUNT.labels(species=species).inc()
    return {"species": species, "probability": probability}

@router.post("/retrain")
def retrain(db: Session = Depends(get_db)):
    success, message = ml_model.train(db)
    if not success:
        MODEL_TRAINING.labels(status="failure").inc()
        raise HTTPException(status_code=400, detail=message)
    
    MODEL_TRAINING.labels(status="success").inc()
    return {"message": message}
