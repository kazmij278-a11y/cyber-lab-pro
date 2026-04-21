# System Info Module Documentation

## 📋 Overview

The `system_info.py` module provides **real-time system monitoring** capabilities for collecting CPU, RAM, Disk, and Network statistics. It's the foundation of the cyber lab's system monitoring features.

---

## 🔧 Module Functions

### 1. `get_system_info()` - Main Entry Point
Returns comprehensive system information in a single call.

```python
from cyber_lab.core.system_info import get_system_info

result = get_system_info()
# Returns:
# {
#     "cpu": {...},
#     "memory": {...},
#     "disk": {...},
#     "network": {...}
# }
```

**Response Format:**
```json
{
  "cpu": {
    "percent": 25.5,
    "count_logical": 8,
    "count_physical": 4,
    "freq_mhz": 2400.0
  },
  "memory": {
    "total_gb": 16.0,
    "available_gb": 8.5,
    "percent": 46.8,
    "used_gb": 7.5
  },
  "disk": {
    "total_gb": 256.0,
    "used_gb": 180.2,
    "free_gb": 75.8,
    "percent": 70.4
  },
  "network": {
    "eth0": {
      "is_up": true,
      "speed_mbps": 1000,
      "mtu": 1500
    },
    "lo": {
      "is_up": true,
      "speed_mbps": 0,
      "mtu": 65536
    }
  }
}
```

---

### 2. `get_cpu_info()` - CPU Statistics

Returns CPU usage and core information.

```python
from cyber_lab.core.system_info import get_cpu_info

cpu = get_cpu_info()
print(f"CPU Usage: {cpu['percent']}%")
print(f"Cores: {cpu['count_logical']} logical, {cpu['count_physical']} physical")
```

**Returns:**
- `percent`: CPU usage percentage (0-100)
- `count_logical`: Number of logical cores
- `count_physical`: Number of physical cores
- `freq_mhz`: CPU frequency in MHz

---

### 3. `get_memory_info()` - RAM Statistics

Returns memory usage information.

```python
from cyber_lab.core.system_info import get_memory_info

memory = get_memory_info()
print(f"Used: {memory['used_gb']:.2f} GB / {memory['total_gb']:.2f} GB")
print(f"Usage: {memory['percent']}%")
```

**Returns:**
- `total_gb`: Total RAM in GB
- `used_gb`: Used RAM in GB
- `available_gb`: Available RAM in GB
- `percent`: Memory usage percentage (0-100)

---

### 4. `get_disk_info()` - Disk Statistics

Returns disk usage for root partition.

```python
from cyber_lab.core.system_info import get_disk_info

disk = get_disk_info()
print(f"Free Space: {disk['free_gb']:.2f} GB")
print(f"Usage: {disk['percent']}%")
```

**Returns:**
- `total_gb`: Total disk space in GB
- `used_gb`: Used disk space in GB
- `free_gb`: Free disk space in GB
- `percent`: Disk usage percentage (0-100)

---

### 5. `get_network_info()` - Network Interfaces

Returns statistics for all network interfaces.

```python
from cyber_lab.core.system_info import get_network_info

network = get_network_info()
for interface, stats in network.items():
    print(f"{interface}: {'UP' if stats['is_up'] else 'DOWN'}")
    print(f"  Speed: {stats['speed_mbps']} Mbps")
```

**Returns Dictionary:**
```
{
  "interface_name": {
    "is_up": bool,           # Interface is active
    "speed_mbps": int,       # Interface speed in Mbps
    "mtu": int               # Maximum transmission unit
  },
  ...
}
```

---

## 🚀 Usage Examples

### Example 1: Simple System Check
```python
from cyber_lab.core.system_info import get_system_info

info = get_system_info()
print(f"CPU: {info['cpu']['percent']}%")
print(f"RAM: {info['memory']['used_gb']:.1f} GB used")
```

### Example 2: Monitor Thresholds
```python
from cyber_lab.core.system_info import get_memory_info, get_disk_info

memory = get_memory_info()
disk = get_disk_info()

# Alert if memory > 80%
if memory['percent'] > 80:
    print("⚠️ WARNING: Memory usage critical!")

# Alert if disk > 85%
if disk['percent'] > 85:
    print("⚠️ WARNING: Low disk space!")
```

### Example 3: Network Monitoring
```python
from cyber_lab.core.system_info import get_network_info

network = get_network_info()
for iface, stats in network.items():
    if stats['is_up']:
        print(f"✓ {iface}: {stats['speed_mbps']} Mbps")
    else:
        print(f"✗ {iface}: DOWN")
```

---

## 🔒 Security Features

- ✅ **Error Handling**: All exceptions caught and logged
- ✅ **Type Hints**: Full type annotations for IDE support
- ✅ **Logging**: All operations logged for audit trail
- ✅ **Non-Destructive**: Read-only operations, no system changes
- ✅ **Safe Conversion**: GB conversion prevents math errors

---

## 📊 Performance

- **Latency**: < 1 second per call (mostly CPU check)
- **Memory**: Minimal memory overhead
- **CPU Impact**: Negligible except during 1-second CPU sampling
- **Safe for Loops**: Can be called repeatedly without issues

---

## 🧪 Testing

Run the demo script to test the module:

```bash
cd cyber-lab
python demo_system_info.py
```

Expected output:
```
============================================================
  CPU INFORMATION
============================================================

  CPU Usage:           25.5%
  Logical Cores:       8
  Physical Cores:      4
  Frequency:           2400.0 MHz

============================================================
  MEMORY (RAM) INFORMATION
============================================================

  Total RAM:           16.00 GB
  Used RAM:            7.50 GB
  Available RAM:       8.50 GB
  Usage Percentage:    46.8%

... etc
```

---

## 📈 Real-World Applications

1. **System Dashboard**: Display live system stats
2. **Performance Alerts**: Trigger alerts on thresholds
3. **Resource Tracking**: Monitor resource usage over time
4. **Incident Response**: Quick system health check
5. **Lab Monitoring**: Track cyber lab resource consumption

---

## 🔗 API Integration

This module is used by FastAPI endpoint:

```
GET /api/system
```

Returns the complete system information as JSON.

---

## 📝 Notes

- CPU percentage includes idle CPU as well
- Disk info reports root (/) partition statistics
- Network speed of 0 means speed not available
- All conversions to GB (1 GB = 1024³ bytes)
