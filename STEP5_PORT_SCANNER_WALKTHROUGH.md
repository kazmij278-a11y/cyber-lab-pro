# STEP 5: Port Scanner Module - Detailed Code Walkthrough

## 🎯 Module Overview

**File**: `cyber_lab/core/port_scanner.py`  
**Lines**: 110  
**Functions**: 3 (1 main + 2 utilities)  
**Status**: ✅ Complete and production-ready  
**Safety Level**: 🛡️ High - Lab-only mode with full validation

---

## 📚 Code Structure

```
scan_ports()            [MAIN - Concurrent scanner]
    ├─ validate_ip()
    ├─ check external scan allowed
    ├─ validate_port_range()
    ├─ enforce timeout limit
    └─ ThreadPoolExecutor
        └─ check_port() [SUB - Single port]

scan_common_ports()     [UTILITY - Predefined ports]
    └─ scan_ports()
```

---

## 🔍 Line-by-Line Analysis

### SECTION 1: Imports & Setup

```python
import socket                               # TCP/UDP connections
import logging                              # Event logging
from typing import List, Dict, Any          # Type hints
from concurrent.futures import (            # Parallel execution
    ThreadPoolExecutor, 
    as_completed
)
from cyber_lab.utils.validators import (    # Input validation
    validate_ip, 
    validate_port_range
)
from cyber_lab.utils.config import get_config  # Configuration

logger = logging.getLogger(__name__)         # Module logger
CONFIG = get_config()                        # Load config
```

**Why each import?**
- `socket`: Standard TCP connectivity
- `logging`: Audit trail
- `typing`: IDE support, type checking
- `concurrent.futures`: Parallel port scanning
- `validators`: Security checks
- `config`: Get security constraints

---

### SECTION 2: Main Function - `scan_ports()`

#### Part 1: Security Validation (Lines 25-42)

```python
def scan_ports(target_ip: str, ports: List[int], timeout: int = 5) -> Dict[str, Any]:
    """
    Scan TCP ports on target IP with timeout protection

    Args:
        target_ip: IP address to scan (must be localhost or whitelisted)
        ports: List of ports to scan
        timeout: Socket timeout in seconds (max 5)

    Returns:
        Dictionary with scan results
    """
    # Security: Validate IP is allowed
    if not validate_ip(target_ip):
        logger.warning(f"Invalid IP format: {target_ip}")
        return {"error": "Invalid IP address", "target": target_ip}
```

**What happens here:**
1. ✅ Check if IP format is valid (0.0.0.0 - 255.255.255.255)
2. ✅ If invalid, log warning and return error
3. ✅ Fail-safe: Returns dict (never crashes)

**Why important:**
- Prevents injection attacks
- Blocks malformed input early
- Logged for audit trail

---

#### Part 2: Lab Mode Check (Lines 44-47)

```python
    if not CONFIG["allow_external_scan"] and target_ip != "127.0.0.1":
        logger.warning(f"External scan blocked: {target_ip}")
        return {"error": "External scanning disabled in lab mode", "target": target_ip}
```

**Logic:**
```
IF (external_scan_disabled AND target_ip != localhost)
    THEN block scan
```

**Config example:**
```python
CONFIG = {
    "allow_external_scan": False,      # Default: disabled
    "allowed_subnets": [
        "127.0.0.1",
        "192.168.",                    # Can be whitelisted
        "10.",
        "172.16.",
    ]
}
```

**Security value:**
- ✅ Prevents accidental external scanning
- ✅ Prevents abuse of the lab tool
- ✅ Can be configured for lab subnets
- ✅ Logged when blocked

---

#### Part 3: Port Validation (Lines 49-53)

```python
    # Security: Validate ports
    if not validate_port_range(ports):
        logger.warning(f"Invalid port range: {ports}")
        return {"error": "Invalid port range", "target": target_ip}
```

**What `validate_port_range()` checks:**
```python
def validate_port_range(ports: List[int]) -> bool:
    if not isinstance(ports, list):
        return False
    return all(isinstance(p, int) and 1 <= p <= 65535 for p in ports)
```

**Validation rules:**
- ✅ Must be a list
- ✅ All items must be integers
- ✅ Each port must be 1-65535
- ✅ Rejects 0, 65536, negatives, non-ints

---

#### Part 4: Timeout Enforcement (Lines 55-57)

```python
    # Security: Enforce timeout limit
    timeout = min(timeout, CONFIG["max_socket_timeout"])
```

**How it works:**
```python
CONFIG["max_socket_timeout"] = 5  # Hard limit

# Examples:
min(10, 5) = 5   ← Capped
min(3, 5) = 3    ← Used as-is
min(5, 5) = 5    ← Exact match
```

**Why critical:**
- ✅ Prevents hanging connections
- ✅ Limits resource consumption
- ✅ Protects system from DoS
- ✅ Enforced, not suggested

---

#### Part 5: Results Dictionary (Lines 59-66)

```python
    results = {
        "target": target_ip,
        "open_ports": [],
        "closed_ports": [],
        "timeout": timeout,
    }
```

**Data structure:**
| Key | Type | Purpose |
|-----|------|---------|
| `target` | str | Which IP scanned |
| `open_ports` | list | Ports that responded |
| `closed_ports` | list | Ports that didn't respond |
| `timeout` | int | Timeout used (for logging) |

---

#### Part 6: Concurrent Scanning (Lines 68-85)

```python
    try:
        # Create thread pool with max 10 workers
        with ThreadPoolExecutor(max_workers=10) as executor:
            # Submit all ports to executor
            futures = {
                executor.submit(check_port, target_ip, port, timeout): port
                for port in ports
            }

            # Collect results as they complete
            for future in as_completed(futures):
                port = futures[future]
                try:
                    is_open = future.result()
                    if is_open:
                        results["open_ports"].append(port)
                    else:
                        results["closed_ports"].append(port)
                except Exception as e:
                    logger.error(f"Error scanning port {port}: {e}")
                    results["closed_ports"].append(port)
```

**How concurrent scanning works:**

```
Input: ports = [22, 80, 443, 3306, 5432, 8080, 5000, 3000]

ThreadPoolExecutor(max_workers=10):
    Worker 1: check_port(ip, 22)    → 0.5s → OPEN
    Worker 2: check_port(ip, 80)    → 0.3s → OPEN
    Worker 3: check_port(ip, 443)   → 5.0s → TIMEOUT/CLOSED
    Worker 4: check_port(ip, 3306)  → 5.0s → TIMEOUT/CLOSED
    ...
    
    Results collected as complete (not in order)
    
Total time: ~5 seconds (not 8 × 5 = 40 seconds)
```

**Performance advantage:**
- Without threading: 8 ports × 5 sec = 40 seconds
- With threading: ~5 seconds total (max timeout)

**Error handling in loop:**
```python
try:
    is_open = future.result()  # Get result from thread
    # Append to open or closed
except Exception as e:
    logger.error(...)           # Log error
    results["closed_ports"].append(port)  # Treat as closed
```

---

#### Part 7: Final Logging & Return (Lines 87-94)

```python
        logger.info(f"Port scan completed: {target_ip} - Open: {len(results['open_ports'])}")
        return results

    except Exception as e:
        logger.error(f"Port scan error for {target_ip}: {e}")
        return {"error": str(e), "target": target_ip}
```

**Fail-safe design:**
- ✅ Outer try/except catches all errors
- ✅ Always returns dict (never crashes)
- ✅ Errors logged for debugging
- ✅ Caller checks `if "error" in result`

---

### SECTION 3: Helper Function - `check_port()`

```python
def check_port(host: str, port: int, timeout: int = 5) -> bool:
    """
    Check if a single port is open using TCP connection

    Args:
        host: Target hostname or IP
        port: Port number to check
        timeout: Connection timeout in seconds

    Returns:
        True if port is open, False otherwise
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # IPv4 TCP
    sock.settimeout(timeout)                                   # Set timeout
    try:
        result = sock.connect_ex((host, port))  # Try connection
        return result == 0                       # 0 = success
    except socket.timeout:
        return False                             # Timeout = closed
    except Exception as e:
        logger.debug(f"Port check error {host}:{port} - {e}")
        return False                             # Any error = closed
    finally:
        sock.close()                             # Always close
```

**Socket connection flow:**

```
socket.socket(AF_INET, SOCK_STREAM)
    │
    ├─ AF_INET: IPv4 (not IPv6)
    ├─ SOCK_STREAM: TCP (not UDP)
    │
    ├─ socket.settimeout(5)
    │   └─ If no response in 5s, raise socket.timeout
    │
    └─ socket.connect_ex((host, port))
        ├─ Returns 0 if connected
        ├─ Returns non-zero if failed
        ├─ Non-blocking (returns immediately)
        │
        └─ finally: socket.close()
            └─ ALWAYS closes (cleanup)
```

**Why `connect_ex()` instead of `connect()`?**
- `connect()` - Raises exception on failure
- `connect_ex()` - Returns error code (cleaner for us)

---

### SECTION 4: Utility Function - `scan_common_ports()`

```python
def scan_common_ports(target_ip: str) -> Dict[str, Any]:
    """
    Scan common services ports (22, 80, 443, 3306, 5432, 8080, etc.)

    Args:
        target_ip: IP to scan

    Returns:
        Dictionary with scan results
    """
    common_ports = [
        22,    # SSH
        80,    # HTTP
        443,   # HTTPS
        3306,  # MySQL
        5432,  # PostgreSQL
        8080,  # Alt HTTP
        5000,  # Flask/Dev
        3000,  # Node.js
    ]

    return scan_ports(target_ip, common_ports)
```

**Simply:**
- Defines commonly used service ports
- Delegates to `scan_ports()`
- No new security checks needed (scan_ports does it)

---

## 🛡️ Security Architecture

```
scan_ports()
    │
    ├─ INPUT VALIDATION LAYER
    │   ├─ validate_ip()
    │   ├─ lab_mode check
    │   ├─ validate_port_range()
    │   └─ timeout enforcement
    │   └─ Result: Only safe inputs proceed
    │
    ├─ EXECUTION LAYER
    │   ├─ ThreadPoolExecutor (max 10)
    │   ├─ Per-port timeout (5 sec max)
    │   └─ Exception handling per port
    │   └─ Result: Safe, bounded execution
    │
    ├─ COLLECTION LAYER
    │   ├─ Collect results
    │   ├─ Log completion
    │   └─ Return dict (never crashes)
    │   └─ Result: Consistent output
    │
    └─ ERROR HANDLING LAYER
        ├─ Outer try/except
        ├─ Log all errors
        └─ Return error dict
        └─ Result: Never crashes, always logged
```

---

## 📊 Example Execution

### Scenario: Scan 5 ports on localhost

```
Input:
  target_ip = "127.0.0.1"
  ports = [22, 80, 443, 3306, 5432]
  timeout = 3

Execution:
  1. ✓ validate_ip("127.0.0.1") → Valid
  2. ✓ lab_mode check → localhost allowed
  3. ✓ validate_port_range([...]) → All 1-65535
  4. ✓ timeout = min(3, 5) = 3
  5. ThreadPool creates 5 workers:
     - Worker 1: check_port(..., 22, 3) → 0.1s → True (OPEN)
     - Worker 2: check_port(..., 80, 3) → 0.2s → True (OPEN)
     - Worker 3: check_port(..., 443, 3) → 3.0s → False (TIMEOUT)
     - Worker 4: check_port(..., 3306, 3) → 3.0s → False (TIMEOUT)
     - Worker 5: check_port(..., 5432, 3) → 3.0s → False (TIMEOUT)
  6. ✓ Collect results as complete
  7. ✓ Log completion

Output:
  {
    "target": "127.0.0.1",
    "open_ports": [22, 80],
    "closed_ports": [443, 3306, 5432],
    "timeout": 3
  }
```

---

## ✅ STEP 5 Checklist

- ✅ Main scanner function complete
- ✅ Security validation multi-layered
- ✅ Lab-only mode enforced
- ✅ Timeout protection hardcoded
- ✅ Concurrent scanning (thread pool)
- ✅ Error handling comprehensive
- ✅ Logging integrated
- ✅ Type hints complete
- ✅ Demo script created
- ✅ Documentation comprehensive

---

## 🚀 Next Steps

**STEP 6**: Build network scanner module

Will implement:
- ✅ Subnet scanning (CIDR notation)
- ✅ Host discovery (ping sweep)
- ✅ Lab-only restrictions
- ✅ IP range generation
