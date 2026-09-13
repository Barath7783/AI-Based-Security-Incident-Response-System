from dataclasses import dataclass
from typing import Optional

@dataclass
class Incident:
    timestamp: str
    source_ip: str
    threat_type: str
    severity: str
    confidence: float
    description: str
    recommendation: str
    status: str = "Open"
    id: Optional[int] = None
