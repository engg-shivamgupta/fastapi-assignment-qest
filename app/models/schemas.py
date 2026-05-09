from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class Client(BaseModel):
    client_id: str = Field(..., alias="_id")
    name: str
    email: str
    phone: str
    birthday: Optional[datetime] = None
    enrollment_date: datetime
    status: str  # active/inactive

class Order(BaseModel):
    order_id: str = Field(..., alias="_id")
    client_id: str
    service_id: str
    amount: float
    status: str  # pending/paid
    created_at: datetime

class Payment(BaseModel):
    payment_id: str = Field(..., alias="_id")
    order_id: str
    amount: float
    payment_date: datetime

class Course(BaseModel):
    course_id: str = Field(..., alias="_id")
    name: str
    instructor: str
    description: str
    status: str  # upcoming/ongoing/completed

class Class(BaseModel):
    class_id: str = Field(..., alias="_id")
    course_id: str
    date_time: datetime
    duration: int  # minutes
    capacity: int
    attendees: List[str]  # client IDs

class Attendance(BaseModel):
    attendance_id: str = Field(..., alias="_id")
    class_id: str
    client_id: str
    attended: bool