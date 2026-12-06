import platform
import psutil
import os
from datetime import datetime

def get_system_info():
    """Get basic operating system information."""

    return {
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor()
    }


def get_cpu_usage():
    """Get CPU usage percentage."""

    return psutil.cpu_percent(interval=1)


def get_memory_usage():
    """Get RAM usage information."""

    memory = psutil.virtual_memory()

    return {
        "total": round(memory.total / (1024 ** 3), 2),
        "used": round(memory.used / (1024 ** 3), 2),
        "available": round(memory.available / (1024 ** 3), 2),
        "percentage": memory.percent
    }


def get_disk_usage():
    """Get disk usage information."""

    root_path = os.path.abspath(os.sep)

    disk = psutil.disk_usage(root_path)

    return {
        "total": round(disk.total / (1024 ** 3), 2),
        "used": round(disk.used / (1024 ** 3), 2),
        "free": round(disk.free / (1024 ** 3), 2),
        "percentage": disk.percent
    }


def get_current_time():
    """Get current system date and time."""

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
