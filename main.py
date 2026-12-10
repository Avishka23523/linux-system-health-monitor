
import time
import os

from report_generator import save_report
from history_logger import save_history

from system_monitor import (
    get_system_info,
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_current_time,
    get_boot_time
)


# Resource-specific thresholds
THRESHOLDS = {
    "cpu": {"warning": 80, "critical": 95},
    "ram": {"warning": 80, "critical": 90},
    "disk": {"warning": 85, "critical": 95}
}


def get_health_status(usage, resource):
    limits = THRESHOLDS[resource]

    if usage >= limits["critical"]:
        return "CRITICAL"
    elif usage >= limits["warning"]:
        return "WARNING"

    return "GOOD"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def main():

    last_report_data = None

    print("Starting Linux System Health Monitor...")

    try:
        while True:

            clear_screen()

            # Collect system information
            system = get_system_info()
            cpu = get_cpu_usage()
            memory = get_memory_usage()
            disk = get_disk_usage()

            cpu_status = get_health_status(cpu, "cpu")
            ram_status = get_health_status(
                memory["percentage"], "ram"
            )
            disk_status = get_health_status(
                disk["percentage"], "disk"
            )

            # Prepare complete monitoring data
            last_report_data = {
                "os": system["system"],
                "version": system["release"],
                "hostname": system["hostname"],
                "architecture": system["machine"],
                "processor": system["processor"],
                "cpu_cores": system["cpu_cores"],
                "boot_time": get_boot_time(),

                "cpu": cpu,
                "cpu_status": cpu_status,

                "ram_total": memory["total"],
                "ram_used": memory["used"],
                "ram_available": memory["available"],
                "ram": memory["percentage"],
                "ram_status": ram_status,

                "disk_total": disk["total"],
                "disk_used": disk["used"],
                "disk_free": disk["free"],
                "disk": disk["percentage"],
                "disk_status": disk_status
            }

            # Save history
            history_path = save_history(last_report_data)

            # System Information
            print("=" * 55)
            print("          LINUX SYSTEM HEALTH MONITOR")
            print("=" * 55)

            print("\n[ SYSTEM INFORMATION ]")
            print("Hostname      :", system["hostname"])
            print("Operating System:", system["system"])
            print("OS Version    :", system["release"])
            print("Architecture  :", system["machine"])
            print("CPU Cores     :", system["cpu_cores"])
            print("Last Boot     :", last_report_data["boot_time"])

            # CPU
            print("\n[ CPU MONITORING ]")
            print(f"CPU Usage     : {cpu:.1f}%")
            print("CPU Status    :", cpu_status)

            # RAM
            print("\n[ MEMORY MONITORING ]")
            print(f"Total RAM     : {memory['total']} GB")
            print(f"Used RAM      : {memory['used']} GB")
            print(f"Available RAM : {memory['available']} GB")
            print(f"RAM Usage     : {memory['percentage']}%")
            print("RAM Status    :", ram_status)

            # Disk
            print("\n[ DISK MONITORING ]")
            print(f"Total Disk    : {disk['total']} GB")
            print(f"Used Disk     : {disk['used']} GB")
            print(f"Free Disk     : {disk['free']} GB")
            print(f"Disk Usage    : {disk['percentage']}%")
            print("Disk Status   :", disk_status)

            print("\nUpdated At    :", get_current_time())

            print("\n" + "=" * 55)
            print("Historical Log:", history_path)
            print("Refreshing every 3 seconds...")
            print("Press CTRL + C to stop monitoring")
            print("=" * 55)

            time.sleep(3)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

    except Exception as error:
        print("\nMonitoring error:", error)

    finally:
        if last_report_data is not None:
            try:
                report_path = save_report(last_report_data)
                print("\nFinal report saved:", report_path)
            except Exception as error:
                print("\nReport saving failed:", error)

        print("\nThank you for using System Health Monitor!")


if __name__ == "__main__":
    main()
