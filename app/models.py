from sqlalchemy import Column, Integer, Float, String, DateTime
from .database import base

class weatherdata(base):
    __tablename__ = 'Weather_data'

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    ghi = Column(Float, nullable=True)
    temp = Column(Float, nullable=True)
    location = Column(String, nullable=True)
    
