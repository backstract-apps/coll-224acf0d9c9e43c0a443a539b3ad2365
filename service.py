from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_application_data(db: Session):

    query = db.query(models.ApplicationData)

    application_data_all = query.all()
    application_data_all = (
        [new_data.to_dict() for new_data in application_data_all]
        if application_data_all
        else application_data_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"application_data_all": application_data_all},
    }
    return res


async def get_application_data_id(db: Session, id: int):

    query = db.query(models.ApplicationData)
    query = query.filter(and_(models.ApplicationData.id == id))

    application_data_one = query.first()

    application_data_one = (
        (
            application_data_one.to_dict()
            if hasattr(application_data_one, "to_dict")
            else vars(application_data_one)
        )
        if application_data_one
        else application_data_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"application_data_one": application_data_one},
    }
    return res


async def post_application_data(db: Session, raw_data: schemas.PostApplicationData):
    record_type: str = raw_data.record_type
    name: str = raw_data.name
    description: str = raw_data.description
    value_string_1: str = raw_data.value_string_1
    value_date_1: datetime.date = raw_data.value_date_1
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "description": description,
        "record_type": record_type,
        "value_date_1": value_date_1,
        "value_string_1": value_string_1,
    }
    new_application_data = models.ApplicationData(**record_to_be_added)
    db.add(new_application_data)
    db.commit()
    db.refresh(new_application_data)
    application_data_inserted_record = new_application_data.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"application_data_inserted_record": application_data_inserted_record},
    }
    return res


async def put_application_data_id(db: Session, raw_data: schemas.PutApplicationDataId):
    id: int = raw_data.id
    record_type: str = raw_data.record_type
    name: str = raw_data.name
    description: str = raw_data.description
    value_string_1: str = raw_data.value_string_1
    value_date_1: datetime.date = raw_data.value_date_1
    created_at: str = raw_data.created_at

    query = db.query(models.ApplicationData)
    query = query.filter(and_(models.ApplicationData.id == id))
    application_data_edited_record = query.first()

    if application_data_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "description": description,
            "record_type": record_type,
            "value_date_1": value_date_1,
            "value_string_1": value_string_1,
        }.items():
            setattr(application_data_edited_record, key, value)

        db.commit()
        db.refresh(application_data_edited_record)

        application_data_edited_record = (
            application_data_edited_record.to_dict()
            if hasattr(application_data_edited_record, "to_dict")
            else vars(application_data_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"application_data_edited_record": application_data_edited_record},
    }
    return res


async def delete_application_data_id(db: Session, id: int):

    query = db.query(models.ApplicationData)
    query = query.filter(and_(models.ApplicationData.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        application_data_deleted = record_to_delete.to_dict()
    else:
        application_data_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"application_data_deleted": application_data_deleted},
    }
    return res
