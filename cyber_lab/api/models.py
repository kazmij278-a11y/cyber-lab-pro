"""
API Models
Pydantic models for request/response validation
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


class PortScanRequest(BaseModel):
    """Request model for port scanning"""
    target_ip: str = Field(..., description="Target IP address")
    ports: List[int] = Field(..., description="List of ports to scan")
    timeout: Optional[int] = Field(5, description="Timeout in seconds")


class PortScanResponse(BaseModel):
    """Response model for port scan results"""
    target: str
    open_ports: List[int]
    closed_ports: List[int]
    timeout: int


class SystemInfoResponse(BaseModel):
    """Response model for system information"""
    cpu: Dict[str, Any]
    memory: Dict[str, Any]
    disk: Dict[str, Any]
    network: Dict[str, Any]


class NetworkScanRequest(BaseModel):
    """Request model for network scanning"""
    subnet: str = Field(..., description="Network subnet in CIDR notation")


class NetworkScanResponse(BaseModel):
    """Response model for network scan results"""
    subnet: str
    active_hosts: List[str]
    scan_method: str


class ThreatDetectionResponse(BaseModel):
    """Response model for threat detection results"""
    timestamp: str
    total_events: int
    brute_force_attacks: List[Dict[str, Any]]
    suspicious_ips: List[Dict[str, Any]]
    anomalies: List[Dict[str, Any]]
    threat_level: str


class VulnerabilitySimRequest(BaseModel):
    """Request model for vulnerability simulation"""
    vuln_type: str = Field(..., description="Type of vulnerability to simulate")


class HealthResponse(BaseModel):
    """Response model for health check"""
    status: str
    version: str
    timestamp: str
