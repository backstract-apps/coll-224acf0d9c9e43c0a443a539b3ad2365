from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/application_data/')
async def get_application_data(db: Session = Depends(get_db)):
    try:
        return await service.get_application_data(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/application_data/id/')
async def get_application_data_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_application_data_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/application_data/')
async def post_application_data(raw_data: schemas.PostApplicationData, db: Session = Depends(get_db)):
    try:
        return await service.post_application_data(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/application_data/id/')
async def put_application_data_id(raw_data: schemas.PutApplicationDataId, db: Session = Depends(get_db)):
    try:
        return await service.put_application_data_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/application_data/id/')
async def delete_application_data_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_application_data_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

