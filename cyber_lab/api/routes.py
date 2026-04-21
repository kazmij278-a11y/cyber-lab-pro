"""
FastAPI Routes
API endpoints for cyber lab operations
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
import logging

from cyber_lab.api.models import (
    PortScanRequest,
    PortScanResponse,
    SystemInfoResponse,
    NetworkScanRequest,
    NetworkScanResponse,
    ThreatDetectionResponse,
    VulnerabilitySimRequest,
    HealthResponse,
)
from cyber_lab.core.port_scanner import scan_ports, scan_common_ports
from cyber_lab.core.system_info import get_system_info
from cyber_lab.core.network_scanner import scan_network, get_local_network_info
from cyber_lab.security.log_analyzer import analyze_logs, get_threat_summary
from cyber_lab.security.threat_detector import detect_threats
from cyber_lab.security.vuln_simulator import simulate_vulnerability, get_all_simulations
from cyber_lab.db.storage import DataStore

logger = logging.getLogger(__name__)
router = APIRouter()
store = DataStore()


@router.get("/")
async def root():
    """
    Root endpoint - redirects to API documentation
    """
    return {
        "message": "Cyber Security Learning Lab API",
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health"
    }


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint

    Returns:
        Health status and version information
    """
    from cyber_lab import __version__
    return HealthResponse(
        status="healthy",
        version=__version__,
        timestamp=datetime.now().isoformat(),
    )


@router.get("/system", response_model=SystemInfoResponse)
async def get_system():
    """
    Get system information (CPU, RAM, Disk, Network)

    Returns:
        System information
    """
    try:
        info = get_system_info()
        return SystemInfoResponse(**info)
    except Exception as e:
        logger.error(f"Error getting system info: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving system info")


@router.post("/scan/ports", response_model=PortScanResponse)
async def scan_tcp_ports(request: PortScanRequest):
    """
    Scan TCP ports on target IP (lab environment only)

    Args:
        request: Port scan request with target and ports

    Returns:
        Port scan results
    """
    try:
        result = scan_ports(request.target_ip, request.ports, request.timeout)
        store.add_scan(result)

        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])

        return PortScanResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error scanning ports: {e}")
        raise HTTPException(status_code=500, detail="Error during port scan")


@router.post("/scan/common-ports", response_model=PortScanResponse)
async def scan_common_services(request: PortScanRequest):
    """
    Scan common service ports on target IP

    Args:
        request: Port scan request with target

    Returns:
        Common port scan results
    """
    try:
        result = scan_common_ports(request.target_ip)
        store.add_scan(result)

        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])

        return PortScanResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error scanning common ports: {e}")
        raise HTTPException(status_code=500, detail="Error during common port scan")


@router.post("/scan/network", response_model=NetworkScanResponse)
async def scan_net(request: NetworkScanRequest):
    """
    Scan network for active hosts (lab environment only)

    Args:
        request: Network scan request with subnet

    Returns:
        Network scan results with active hosts
    """
    try:
        result = scan_network(request.subnet)
        store.add_scan(result)

        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])

        return NetworkScanResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error scanning network: {e}")
        raise HTTPException(status_code=500, detail="Error during network scan")


@router.get("/network/local")
async def get_local_network():
    """
    Get local network information

    Returns:
        Local network details
    """
    try:
        info = get_local_network_info()
        return info
    except Exception as e:
        logger.error(f"Error getting local network info: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving network info")


@router.post("/threat/detect", response_model=ThreatDetectionResponse)
async def detect_threats_endpoint(events: list):
    """
    Detect threats from security events

    Args:
        events: List of security events

    Returns:
        Threat detection results
    """
    try:
        threats = detect_threats(events)
        store.add_threat(threats)
        return ThreatDetectionResponse(**threats)
    except Exception as e:
        logger.error(f"Error detecting threats: {e}")
        raise HTTPException(status_code=500, detail="Error during threat detection")


@router.post("/vulnerability/simulate")
async def simulate_vuln(request: VulnerabilitySimRequest):
    """
    Simulate a vulnerability for training

    Args:
        request: Vulnerability type to simulate

    Returns:
        Simulated vulnerability data
    """
    try:
        result = simulate_vulnerability(request.vuln_type)
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error simulating vulnerability: {e}")
        raise HTTPException(status_code=500, detail="Error during vulnerability simulation")


@router.get("/vulnerability/list")
async def list_vulnerabilities():
    """
    Get list of available vulnerability simulations

    Returns:
        List of vulnerability types
    """
    try:
        return get_all_simulations()
    except Exception as e:
        logger.error(f"Error listing vulnerabilities: {e}")
        raise HTTPException(status_code=500, detail="Error listing vulnerabilities")


@router.get("/scans/history")
async def get_scan_history():
    """
    Get history of all scans

    Returns:
        List of past scans
    """
    try:
        scans = store.get_scans()
        return {"count": len(scans), "scans": scans[-20:]}  # Return last 20
    except Exception as e:
        logger.error(f"Error getting scan history: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving scan history")


@router.get("/threats/history")
async def get_threat_history():
    """
    Get history of detected threats

    Returns:
        List of detected threats
    """
    try:
        threats = store.get_threats()
        return {"count": len(threats), "threats": threats[-20:]}  # Return last 20
    except Exception as e:
        logger.error(f"Error getting threat history: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving threat history")
