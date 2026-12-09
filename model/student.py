from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime
from database import Base

class Student(Base):
    __tablename__="students"
    id=Column[int](Integer,primary_key=True, autoincrement=True)
    roll=Column[str](String(50))
    name=Column(String(50))
    session=Column(String(50))
    email=Column(String(50))
    address=Column(String(50))
    department=Column(String(50))
    phone=Column(String(50))
    created_at=Column(DateTime,default=datetime.now)
    updated_at=Column(DateTime,default=datetime.now, onupdate= datetime.now)




