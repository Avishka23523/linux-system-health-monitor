
import platform
import psutil
import os
import socket

from datetime import datetime


def get_system_info():
    """Get operating system and hardware information."""

    return {
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "hostname": socket.gethostname(),
        "cpu_cores": psutil.cpu_count(logical=True)
    }


def get_cpu_usage():
    """Get CPU usage percentage."""

    return round(psutil.cpu_percent(interval=1), 1)


def get_memory_usage():
    """Get RAM usage information."""

    memory = psutil.virtual_memory()

    return {
        "total": round(memory.total / (1024 ** 3), 2),
        "used": round(memory.used / (1024 ** 3), 2),
        "available": round(memory.available / (1024 ** 3), 2),
        "percentage": round(memory.percent, 1)
    }


def get_disk_usage():
    """Get disk usage information."""

    root_path = os.path.abspath(os.sep)
    disk = psutil.disk_usage(root_path)

    return {
        "total": round(disk.total / (1024 ** 3), 2),
        "used": round(disk.used / (1024 ** 3), 2),
        "free": round(disk.free / (1024 ** 3), 2),
        "percentage": round(disk.percent, 1)
    }


def get_current_time():
    """Get current system date and time."""

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_boot_time():
    """Get system last boot time."""

    boot_timestamp = psutil.boot_time()

    return datetime.fromtimestamp(
        boot_timestamp
    ).strftime("%Y-%m-%d %H:%M:%S")
