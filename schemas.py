from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ApplicationData(BaseModel):
    record_type: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    value_string_1: Optional[str]=None
    value_date_1: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadApplicationData(BaseModel):
    record_type: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    value_string_1: Optional[str]=None
    value_date_1: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostApplicationData(BaseModel):
    record_type: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    value_string_1: Optional[str]=None
    value_date_1: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicationDataId(BaseModel):
    id: Optional[int]=None
    record_type: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    value_string_1: Optional[str]=None
    value_date_1: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

