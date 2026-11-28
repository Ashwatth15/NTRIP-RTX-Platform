from sqlalchemy import Column, Integer, String, BigInteger, Float, DateTime
from datetime import datetime
from backend.database import Base

class ConnectionSession(Base):
    __tablename__ = "connection_sessions"

    id = Column(Integer, primary_key=True, index=True)
    session_type = Column(String(20), nullable=False) # "SERVER" or "CLIENT"
    mountpoint = Column(String(50), nullable=False)
    username = Column(String(50), default="anonymous")
    client_ip = Column(String(45), nullable=False)
    client_port = Column(Integer, nullable=False)
    user_agent = Column(String(150), default="unknown")
    connected_at = Column(DateTime, default=datetime.utcnow)
    disconnected_at = Column(DateTime, nullable=True)
    bytes_transferred = Column(BigInteger, default=0)
    packets_transferred = Column(BigInteger, default=0)
    last_known_lat = Column(Float, nullable=True)
    last_known_lon = Column(Float, nullable=True)
    disconnect_reason = Column(String(100), default="Normal Disconnect")
