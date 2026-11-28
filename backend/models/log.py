from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from backend.database import Base

class SystemLog(Base):
    __tablename__ = "system_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    log_level = Column(String(10), nullable=False) # "INFO", "WARNING", "ERROR"
    component = Column(String(30), nullable=False) # "CASTER", "SERVER", "CLIENT", "AUTH", "API"
    mountpoint = Column(String(50), nullable=True)
    message = Column(Text, nullable=False)
    metadata_json = Column(Text, nullable=True)
