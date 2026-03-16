from sqlalchemy import Column, Integer, String, Float, DateTime
from database import Base
import datetime

class TrafficHistory(Base):
    __tablename__ = "traffic_history"

    id = Column(Integer, primary_key=True, index=True)
    intersection_id = Column(String, index=True)
    vehicle_count = Column(Integer)
    density = Column(Float)
    signal_state = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class SystemAlert(Base):
    __tablename__ = "system_alerts"

    id = Column(Integer, primary_key=True, index=True)
    intersection_id = Column(String)
    severity = Column(String)
    message = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
