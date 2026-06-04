from pydantic import BaseModel
from typing import Optional

class IrisBase(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float
    species: str

class IrisCreate(IrisBase):
    pass

class IrisUpdate(BaseModel):
    sepal_length: Optional[float] = None
    sepal_width: Optional[float] = None
    petal_length: Optional[float] = None
    petal_width: Optional[float] = None
    species: Optional[str] = None

class IrisResponse(IrisBase):
    id: int

    class Config:
        from_attributes = True

class PredictionInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

class PredictionResponse(BaseModel):
    species: str
    probability: float
