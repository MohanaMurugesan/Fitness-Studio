from pydantic import BaseModel
from datetime import datetime
from typing import Optional
import uuid

class ClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

class ClassResponse(BaseModel):
    id: uuid.UUID
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

class BookingCreate(BaseModel):
    class_id: str
    client_name: str
    client_email: str

class BookingResponse(BaseModel):
    id: uuid.UUID
    class_id: uuid.UUID
    user_id: uuid.UUID
    client_name: str
    client_email: str
    created_at: datetime