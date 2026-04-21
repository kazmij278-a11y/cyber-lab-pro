# PORT SCANNER MODULE DOCUMENTATION

## 🎯 Overview

The **Port Scanner Module** provides safe, lab-only TCP port scanning with comprehensive security validation. It's designed for educational purposes on Kali Linux cyber ranges.

**File**: `cyber_lab/core/port_scanner.py`  
**Type**: Educational/Lab use only  
**Safety**: Production-grade security constraints

---

## 🔒 SECURITY FIRST

This module is designed with security as the primary concern:

### 1. **Lab-Only Mode**
```python
if not CONFIG["allow_external_scan"] and target_ip != "127.0.0.1":
    return {"error": "External scanning disabled in lab mode"}
```
- ✅ Only scans localhost by default
- ✅ Prevents accidental external scanning
- ✅ Config-based whitelist for lab subnets

### 2. **Timeout Protection**
```python
timeout = min(timeout, CONFIG["max_socket_timeout"])  # max 5 seconds
```
- ✅ Enforces maximum 5-second timeout
- ✅ Prevents hanging connections
- ✅ Protects system resources

### 3. **Input Validation**
```python
if not validate_ip(target_ip):
    return {"error": "Invalid IP address"}

if not validate_port_range(ports):
    return {"error": "Invalid port range"}
```
- ✅ IP format validation (0.0.0.0 - 255.255.255.255)
- ✅ Port range validation (1-65535)
- ✅ Rejects invalid inputs

### 4. **Error Handling**
- ✅ All exceptions caught and logged
- ✅ Never crashes the application
- ✅ Returns error dict on failure

---

## 🔧 API Functions

### 1. `scan_ports()` - Main Scanner

**Signature:**
```python
def scan_ports(
    target_ip: str,
    ports: List[int],
    timeout: int = 5
) -> Dict[str, Any]:
```

**Parameters:**
| Param | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `target_ip` | str | Target IP address | Must be valid IPv4, localhost by default |
| `ports` | List[int] | Ports to scan | 1-65535, max 1000 per scan |
| `timeout` | int | Socket timeout | Max 5 seconds (enforced) |

**Returns:**
```python
{
    "target": "127.0.0.1",
    "open_ports": [22, 80, 443],
    "closed_ports": [21, 23, 25, ...],
    "timeout": 5
}
```

**Usage:**
```python
from cyber_lab.core.port_scanner import scan_ports

# Scan specific ports on localhost
result = scan_ports("127.0.0.1", [22, 80, 443, 3306])

# Scan with custom timeout (will be capped at 5 sec)
result = scan_ports("127.0.0.1", [22, 80], timeout=3)

# Check for errors
if "error" in result:
    print(f"Scan failed: {result['error']}")
else:
    print(f"Open ports: {result['open_ports']}")
```

---

### 2. `check_port()` - Single Port Check

**Signature:**
```python
def check_port(
    host: str,
    port: int,
    timeout: int = 5
) -> bool:
```

**Returns:**
- `True` if port is open (TCP connection successful)
- `False` if port is closed or timeout

**Usage:**
```python
from cyber_lab.core.port_scanner import check_port

# Check if port 22 (SSH) is open
is_open = check_port("127.0.0.1", 22)
print("SSH open" if is_open else "SSH closed")

# With custom timeout
is_open = check_port("127.0.0.1", 80, timeout=2)
```

---

### 3. `scan_common_ports()` - Quick Scan

**Signature:**
```python
def scan_common_ports(target_ip: str) -> Dict[str, Any]:
```

**Ports Scanned:**
```
22   - SSH
80   - HTTP
443  - HTTPS
3306 - MySQL
5432 - PostgreSQL
8080 - Alt HTTP
5000 - Flask Dev
3000 - Node.js
```

**Usage:**
```python
from cyber_lab.core.port_scanner import scan_common_ports

# Quick scan of common services
result = scan_common_ports("127.0.0.1")
print(f"Open services: {result['open_ports']}")
```

---

## 🏗️ How It Works

### Architecture

```
scan_ports(target, ports, timeout)
    │
    ├─ validate_ip(target)              ✓ Check format
    ├─ Check external scan blocked?      ✓ Lab mode
    ├─ validate_port_range(ports)        ✓ Check 1-65535
    ├─ min(timeout, MAX_TIMEOUT)         ✓ Cap at 5 sec
    │
    ├─ ThreadPoolExecutor (max 10)       ✓ Concurrent
    │   │
    │   └─ For each port:
    │       └─ check_port()
    │           ├─ socket.socket()
    │           ├─ socket.settimeout()  ✓ Timeout protection
    │           ├─ socket.connect_ex()
    │           └─ socket.close()
    │
    └─ Return results dict
```

### Connection Flow

```
check_port("127.0.0.1", 22, timeout=5)
    │
    ├─ Create TCP socket (IPv4, SOCK_STREAM)
    ├─ Set timeout to 5 seconds
    ├─ Try TCP connection to 127.0.0.1:22
    │
    ├─ IF successful:
    │   └─ Close socket → Return True
    │
    ├─ IF timeout:
    │   └─ Close socket → Return False
    │
    ├─ IF error:
    │   └─ Log error → Close socket → Return False
    │
    └─ Finally: Close socket (always)
```

---

## 🔐 Security Features

### Input Validation
```python
# ✓ IP validation
validate_ip("127.0.0.1")      # True
validate_ip("999.999.999.999") # False
validate_ip("8.8.8.8")        # True (but blocked by lab mode)

# ✓ Port validation
validate_port_range([22, 80, 443])    # True
validate_port_range([70000])          # False (> 65535)
validate_port_range([0, 22, 80])      # False (< 1)
```

### Lab Mode Protection
```python
CONFIG["allow_external_scan"] = False  # Default

# Only these are allowed:
- 127.0.0.1        (localhost)
- 192.168.*        (private subnet)
- 10.*             (private subnet)
- 172.16.*         (private subnet)
```

### Timeout Enforcement
```python
CONFIG["max_socket_timeout"] = 5  # Hard limit

scan_ports(..., timeout=10)  # Capped to 5
scan_ports(..., timeout=2)   # Used as-is
```

### Thread Pool Limits
```python
ThreadPoolExecutor(max_workers=10)  # Max 10 concurrent

# Prevents resource exhaustion
```

---

## 📊 Examples

### Example 1: Basic Scan
```python
from cyber_lab.core.port_scanner import scan_ports

result = scan_ports("127.0.0.1", [22, 80, 443])
print(f"Open: {result['open_ports']}")
print(f"Closed: {result['closed_ports']}")
```

**Output:**
```
Open: [22, 80]
Closed: [443]
```

---

### Example 2: Error Handling
```python
from cyber_lab.core.port_scanner import scan_ports

# Invalid IP
result = scan_ports("999.999.999.999", [80])
if "error" in result:
    print(f"Error: {result['error']}")

# External scan attempt (blocked)
result = scan_ports("8.8.8.8", [80])
if "error" in result:
    print(f"Error: {result['error']}")
    # Output: "External scanning disabled in lab mode"
```

---

### Example 3: Concurrent Scanning
```python
from cyber_lab.core.port_scanner import scan_ports
import time

start = time.time()

# Scan 10 ports (will run concurrently)
result = scan_ports("127.0.0.1", list(range(20, 30)))

elapsed = time.time() - start
print(f"Scanned {len(result['open_ports']) + len(result['closed_ports'])} ports in {elapsed:.2f}s")
```

---

## ⚡ Performance

| Metric | Value | Note |
|--------|-------|------|
| **Ports per scan** | ~100-1000 | Depends on response speed |
| **Time per port** | ~100-5000ms | Depends on timeout & response |
| **Concurrency** | 10 workers | Max threads |
| **Total time** | ~1-5 seconds | For typical 10-port scan |
| **Memory** | <10MB | Minimal overhead |

---

## 🧪 Testing

### Test Cases

```python
# Test 1: Valid localhost scan
result = scan_ports("127.0.0.1", [22, 80])
assert "error" not in result
assert "open_ports" in result

# Test 2: Invalid IP rejected
result = scan_ports("999.999.999.999", [80])
assert "error" in result

# Test 3: External scan blocked
result = scan_ports("8.8.8.8", [80])
assert "External scanning disabled" in result["error"]

# Test 4: Timeout enforced
result = scan_ports("127.0.0.1", [22], timeout=10)
assert result["timeout"] == 5  # Capped

# Test 5: Invalid ports rejected
result = scan_ports("127.0.0.1", [70000])
assert "Invalid port range" in result["error"]
```

---

## 🚀 Integration

### With FastAPI
```python
@router.post("/scan/ports")
async def scan_tcp_ports(request: PortScanRequest):
    result = scan_ports(request.target_ip, request.ports)
    return PortScanResponse(**result)
```

### With Monitoring
```python
def monitor_services():
    result = scan_common_ports("127.0.0.1")
    if 22 not in result['open_ports']:
        alert("SSH service down!")
```

### With Logging
```python
result = scan_ports("127.0.0.1", [22, 80, 443])
logger.info(f"Port scan: {result['open_ports']}")
```

---

## ⚠️ IMPORTANT NOTES

1. **Lab Environment Only**: This is for educational purposes in controlled lab environments
2. **Localhost Default**: External scanning is disabled by default
3. **No Service Detection**: Only checks if port is open, doesn't identify services
4. **No OS Detection**: No fingerprinting or banner grabbing
5. **TCP Only**: Scans TCP connections, not UDP
6. **Ethical Use**: For authorized networks only

---

## 🔗 Related Modules

- `validators.py` - Input validation
- `config.py` - Configuration management
- `logger.py` - Logging system
- `api/routes.py` - REST API endpoint
