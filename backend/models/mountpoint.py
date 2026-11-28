from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime
from datetime import datetime
from backend.database import Base

class Mountpoint(Base):
    __tablename__ = "mountpoints"

    id = Column(Integer, primary_key=True, index=True)
    identifier = Column(String(50), unique=True, index=True, nullable=False)
    mount_password = Column(String(100), nullable=False)
    format_type = Column(String(30), default="RTCM 3.3")
    format_details = Column(String(100), default="1005(1),1074(1),1084(1),1094(1),1124(1)")
    carrier = Column(Integer, default=2)
    nav_system = Column(String(50), default="GPS+GLO+GAL+BDS")
    country = Column(String(10), default="IND")
    latitude = Column(Float, default=28.6139)
    longitude = Column(Float, default=77.2090)
    altitude = Column(Float, default=215.0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
