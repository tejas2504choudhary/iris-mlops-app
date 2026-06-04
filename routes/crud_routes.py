from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from database.database import get_db
from models.domain import IrisRecord
from models.schemas import IrisCreate, IrisUpdate, IrisResponse
from monitoring.metrics import CRUD_OPERATIONS

router = APIRouter(prefix="/iris", tags=["CRUD"])

@router.post("/", response_model=IrisResponse)
def create_iris(iris: IrisCreate, db: Session = Depends(get_db)):
    try:
        db_iris = IrisRecord(**iris.model_dump())
        db.add(db_iris)
        db.commit()
        db.refresh(db_iris)
        CRUD_OPERATIONS.labels(operation="create", status="success").inc()
        return db_iris
    except Exception as e:
        CRUD_OPERATIONS.labels(operation="create", status="error").inc()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[IrisResponse])
def read_iris_list(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    try:
        records = db.query(IrisRecord).offset(skip).limit(limit).all()
        CRUD_OPERATIONS.labels(operation="read_list", status="success").inc()
        return records
    except Exception:
        CRUD_OPERATIONS.labels(operation="read_list", status="error").inc()
        raise HTTPException(status_code=500, detail="Error fetching records")

@router.get("/{iris_id}", response_model=IrisResponse)
def read_iris(iris_id: int, db: Session = Depends(get_db)):
    db_iris = db.query(IrisRecord).filter(IrisRecord.id == iris_id).first()
    if db_iris is None:
        CRUD_OPERATIONS.labels(operation="read_one", status="not_found").inc()
        raise HTTPException(status_code=404, detail="Record not found")
    CRUD_OPERATIONS.labels(operation="read_one", status="success").inc()
    return db_iris

@router.put("/{iris_id}", response_model=IrisResponse)
def update_iris(iris_id: int, iris: IrisUpdate, db: Session = Depends(get_db)):
    db_iris = db.query(IrisRecord).filter(IrisRecord.id == iris_id).first()
    if db_iris is None:
        CRUD_OPERATIONS.labels(operation="update", status="not_found").inc()
        raise HTTPException(status_code=404, detail="Record not found")
    
    try:
        update_data = iris.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_iris, key, value)
        
        db.commit()
        db.refresh(db_iris)
        CRUD_OPERATIONS.labels(operation="update", status="success").inc()
        return db_iris
    except Exception as e:
        CRUD_OPERATIONS.labels(operation="update", status="error").inc()
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{iris_id}")
def delete_iris(iris_id: int, db: Session = Depends(get_db)):
    db_iris = db.query(IrisRecord).filter(IrisRecord.id == iris_id).first()
    if db_iris is None:
        CRUD_OPERATIONS.labels(operation="delete", status="not_found").inc()
        raise HTTPException(status_code=404, detail="Record not found")
    
    try:
        db.delete(db_iris)
        db.commit()
        CRUD_OPERATIONS.labels(operation="delete", status="success").inc()
        return {"message": "Record deleted successfully"}
    except Exception as e:
        CRUD_OPERATIONS.labels(operation="delete", status="error").inc()
        raise HTTPException(status_code=400, detail=str(e))
