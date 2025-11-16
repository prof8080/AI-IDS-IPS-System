# backend/app/models/schemas.py
from pydantic import BaseModel
from typing import Optional

class Packet(BaseModel):
    timestamp: float
    length: int
    protocol: Optional[str]
    source_ip: str
    destination_ip: str
    source_port: Optional[int]
    destination_port: Optional[int]
    payload_size: int

class Alert(BaseModel):
    timestamp: float
    source_ip: str
    destination_ip: str
    threat_type: str
    severity: str
    details: str # JSON string of the full packet data
    status: str = "New"