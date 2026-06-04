from sqlalchemy import Column, Integer, Float, String
from database.database import Base

class IrisRecord(Base):
    __tablename__ = "iris_records"

    id = Column(Integer, primary_key=True, index=True)
    sepal_length = Column(Float, nullable=False)
    sepal_width = Column(Float, nullable=False)
    petal_length = Column(Float, nullable=False)
    petal_width = Column(Float, nullable=False)
    species = Column(String(50), nullable=False)
