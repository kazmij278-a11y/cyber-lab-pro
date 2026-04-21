# NETWORK SCANNER MODULE DOCUMENTATION

## 🎯 Overview

The **Network Scanner Module** provides safe, lab-only subnet scanning with host discovery using ICMP ping sweeps. It's designed for discovering active hosts on local networks in controlled lab environments.

**File**: `cyber_lab/core/network_scanner.py`  
**Type**: Educational/Lab use only  
**Method**: ICMP Ping sweep + CIDR notation  
**Safety**: 🛡️ High - Lab subnets only

---

## 🔒 SECURITY FIRST

This module is designed with education and lab safety in mind:

### 1. **Lab Subnets Only**
```python
allowed_subnets = [
    "127.0.0.1",     # Localhost
    "192.168.",      # Private
    "10.",           # Private
    "172.16.",       # Private
]

if not any(subnet.startswith(allowed) for allowed in allowed_subnets):
    return {"error": "Only lab subnets allowed"}
```

### 2. **CIDR Validation**
```python
# Validates format: X.X.X.X/Y
# Checks: IP is valid, /Y is 0-32
```

### 3. **Ping Sweep Method**
- ✅ Non-invasive (standard ICMP)
- ✅ Respects firewall rules
- ✅ Doesn't trigger IDS alerts (usually)
- ✅ Only discovers responding hosts

### 4. **Timeout Protection**
```python
subprocess.run(["ping", ...], timeout=2)  # 2 sec max per host
```

---

## 🔧 API Functions

### 1. `scan_network()` - Main Scanner

**Signature:**
```python
def scan_network(subnet: str) -> Dict[str, Any]:
```

**Parameters:**
| Param | Type | Description | Format |
|-------|------|-------------|--------|
| `subnet` | str | Network to scan | CIDR notation (e.g., "192.168.1.0/24") |

**Returns:**
```python
{
    "subnet": "192.168.1.0/24",
    "active_hosts": ["192.168.1.1", "192.168.1.50", "192.168.1.100"],
    "scan_method": "ping_sweep"
}
```

**Usage:**
```python
from cyber_lab.core.network_scanner import scan_network

# Scan a subnet
result = scan_network("192.168.1.0/24")

if "error" in result:
    print(f"Error: {result['error']}")
else:
    print(f"Found {len(result['active_hosts'])} hosts")
    for host in result['active_hosts']:
        print(f"  - {host}")
```

**Error Cases:**
```python
# Invalid subnet format
result = scan_network("192.168.1.0")  # Missing /24
# Returns: {"error": "Invalid subnet format", ...}

# External subnet blocked
result = scan_network("8.8.8.0/24")  # Google DNS
# Returns: {"error": "Only lab subnets allowed", ...}
```

---

### 2. `is_host_up()` - Single Host Check

**Signature:**
```python
def is_host_up(ip: str) -> bool:
```

**Parameters:**
| Param | Type | Description |
|-------|------|-------------|
| `ip` | str | IP address to ping |

**Returns:**
- `True` if host responds to ping
- `False` if timeout or error

**Implementation:**
```python
subprocess.run(
    ["ping", "-c", "1", "-W", "1000", ip],
    capture_output=True,
    timeout=2
)
# -c 1: Send 1 packet
# -W 1000: 1000ms timeout per packet
# timeout=2: Overall timeout
```

**Usage:**
```python
from cyber_lab.core.network_scanner import is_host_up

if is_host_up("192.168.1.1"):
    print("Gateway is up")
else:
    print("Gateway is down")
```

---

### 3. `generate_ip_range()` - CIDR Expansion

**Signature:**
```python
def generate_ip_range(subnet: str) -> List[str]:
```

**Parameters:**
| Param | Type | Description |
|-------|------|-------------|
| `subnet` | str | CIDR subnet notation |

**Returns:**
```python
["192.168.1.1", "192.168.1.2", ..., "192.168.1.254"]
```

**Usage:**
```python
from cyber_lab.core.network_scanner import generate_ip_range

ips = generate_ip_range("192.168.1.0/24")
print(f"Total IPs: {len(ips)}")

# Excludes network and broadcast addresses
print(f"First: {ips[0]}")    # 192.168.1.1
print(f"Last: {ips[-1]}")    # 192.168.1.254
# Not: 192.168.1.0 (network) or 192.168.1.255 (broadcast)
```

---

### 4. `is_lab_subnet()` - Security Check

**Signature:**
```python
def is_lab_subnet(subnet: str) -> bool:
```

**Returns:**
- `True` if subnet is in allowed lab ranges
- `False` if external/blocked

**Allowed Subnets:**
```python
"127.0.0.1"     # Localhost
"192.168."      # Private (192.168.0.0/16)
"10."           # Private (10.0.0.0/8)
"172.16."       # Private (172.16.0.0/12)
```

**Usage:**
```python
from cyber_lab.core.network_scanner import is_lab_subnet

print(is_lab_subnet("192.168.1.0/24"))  # True
print(is_lab_subnet("8.8.8.0/24"))      # False
```

---

### 5. `get_local_network_info()` - Network Details

**Signature:**
```python
def get_local_network_info() -> Dict[str, Any]:
```

**Returns:**
```python
{
    "hostname": "kali-lab",
    "local_ip": "192.168.1.50"
}
```

**Usage:**
```python
from cyber_lab.core.network_scanner import get_local_network_info

info = get_local_network_info()
print(f"This machine: {info['hostname']} ({info['local_ip']})")
```

---

## 📚 CIDR Notation Guide

### What is CIDR?

CIDR (Classless Inter-Domain Routing) is notation for IP subnets:
```
IP_ADDRESS/PREFIX_LENGTH

Example: 192.168.1.0/24
         │              │
         IP             Number of bits for network
```

### Common CIDR Notation

| CIDR | Decimal | Usable IPs | Use Case |
|------|---------|-----------|----------|
| /32 | 255.255.255.255 | 1 | Single host |
| /30 | 255.255.255.252 | 2 | Point-to-point |
| /28 | 255.255.255.240 | 14 | Small lab |
| /27 | 255.255.255.224 | 30 | Lab subnet |
| /26 | 255.255.255.192 | 62 | Lab network |
| /24 | 255.255.255.0 | 254 | Standard LAN |
| /16 | 255.255.0.0 | 65534 | Large network |
| /8 | 255.0.0.0 | 16M+ | Class A |

### Examples

```
192.168.1.0/24
├─ Network address: 192.168.1.0
├─ Broadcast: 192.168.1.255
└─ Usable IPs: 192.168.1.1 - 192.168.1.254 (254 hosts)

10.0.0.0/16
├─ Network address: 10.0.0.0
├─ Broadcast: 10.0.255.255
└─ Usable IPs: 10.0.0.1 - 10.0.255.254 (65534 hosts)

127.0.0.0/24
├─ Network address: 127.0.0.0
├─ Broadcast: 127.0.0.255
└─ Usable IPs: 127.0.0.1 - 127.0.0.254 (localhost)
```

---

## 🔍 How Ping Sweep Works

### Step-by-Step Process

```
scan_network("192.168.1.0/24")
    │
    ├─ 1. Validate subnet format ✓
    ├─ 2. Check if lab subnet ✓
    ├─ 3. Generate IP range
    │   └─ 254 IPs: 192.168.1.1 - 192.168.1.254
    │
    ├─ 4. Ping each IP sequentially
    │   ├─ Ping 192.168.1.1
    │   │   ├─ Response in 2ms → ACTIVE
    │   │   └─ Add to results
    │   ├─ Ping 192.168.1.2
    │   │   ├─ Timeout → INACTIVE
    │   │   └─ Skip
    │   ├─ Ping 192.168.1.3
    │   │   ├─ Response in 5ms → ACTIVE
    │   │   └─ Add to results
    │   └─ ... (repeat for all 254)
    │
    ├─ 5. Log completion
    │   └─ "Found 3 active hosts"
    │
    └─ 6. Return results
        └─ {"active_hosts": ["192.168.1.1", ...]}
```

---

## 📊 Example Usage

### Example 1: Scan Your Lab Network

```python
from cyber_lab.core.network_scanner import scan_network

# Scan your local network
result = scan_network("192.168.1.0/24")

print(f"Subnet: {result['subnet']}")
print(f"Active hosts: {len(result['active_hosts'])}")

for host in result['active_hosts']:
    print(f"  ✓ {host}")
```

---

### Example 2: Find Local Machine

```python
from cyber_lab.core.network_scanner import get_local_network_info, is_host_up

info = get_local_network_info()
print(f"Machine: {info['hostname']}")
print(f"IP: {info['local_ip']}")

if is_host_up(info['local_ip']):
    print("✓ Local machine is reachable")
```

---

### Example 3: Small Test Subnet

```python
from cyber_lab.core.network_scanner import scan_network, generate_ip_range

# Generate IPs first
ips = generate_ip_range("192.168.1.0/28")
print(f"Subnet has {len(ips)} usable IPs")

# Then scan
result = scan_network("192.168.1.0/28")
print(f"Found {len(result['active_hosts'])} active")
```

---

## 🛡️ Security Features

### 1. Whitelist-Only
```python
# Only these prefixes allowed
"127.0.0.1"     # Localhost
"192.168."      # Private
"10."           # Private
"172.16."       # Private

# Blocks everything else
```

### 2. Format Validation
```python
# Validates:
# - Valid IP format (0.0.0.0 - 255.255.255.255)
# - CIDR notation (/0 to /32)
# - Rejects malformed input
```

### 3. Error Handling
```python
# Returns error dict, never crashes
# All errors logged for audit trail
```

### 4. Non-Invasive Method
```python
# Uses standard ICMP ping
# No port scanning
# No service enumeration
# No fingerprinting
```

---

## ⚡ Performance

| Metric | Value | Note |
|--------|-------|------|
| **Per IP** | ~2 seconds | (1 sec timeout + overhead) |
| **/30** (2 IPs) | ~4 seconds | 2 hosts |
| **/28** (14 IPs) | ~30 seconds | Small lab |
| **/24** (254 IPs) | ~8-10 minutes | Full subnet |
| **Memory** | <5MB | Minimal |

---

## ⚠️ Important Notes

1. **Requires Ping**: Host must respond to ICMP
2. **Firewall Dependent**: Blocked IPs won't respond
3. **Sequential Scanning**: IPs scanned one at a time
4. **Lab Environment**: For authorized networks only
5. **Timeout is Fixed**: 2 seconds per host

---

## 🔗 Integration Points

### With FastAPI
```python
@router.post("/scan/network")
async def scan_net(request: NetworkScanRequest):
    result = scan_network(request.subnet)
    return NetworkScanResponse(**result)
```

### With System Monitoring
```python
local_info = get_local_network_info()
network_result = scan_network(f"{local_info['local_ip']}/24")
```

### With Port Scanner
```python
# Find active hosts first
hosts = scan_network("192.168.1.0/24")

# Then scan ports on each
for host in hosts['active_hosts']:
    port_result = scan_ports(host, [22, 80, 443])
```

---

## 🧪 Test Cases

```python
# Test 1: Valid lab subnet
result = scan_network("192.168.1.0/24")
assert "error" not in result
assert "active_hosts" in result

# Test 2: Invalid format
result = scan_network("192.168.1.0")  # Missing /24
assert "error" in result

# Test 3: External blocked
result = scan_network("8.8.8.0/24")
assert "Only lab subnets allowed" in result["error"]

# Test 4: Localhost
result = scan_network("127.0.0.0/30")
assert "error" not in result
```
