
import time
import os
from report_generator import save_report

from system_monitor import (
    get_system_info,
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_current_time
)


def get_health_status(usage):

    if usage >= 95:
        return "CRITICAL"

    elif usage >= 85:
        return "WARNING"

    else:
        return "GOOD"


def main():
    
    last_report_data = None

    try:

        while True:

            os.system("cls")

            print("=" * 50)
            print("        LINUX SYSTEM HEALTH MONITOR")
            print("=" * 50)

            system = get_system_info()

            cpu = get_cpu_usage()
            memory = get_memory_usage()
            disk = get_disk_usage()
            
            last_report_data = {
    "os": system["system"],
    "version": system["release"],
    "cpu": cpu,
    "cpu_status": get_health_status(cpu),
    "ram": memory["percentage"],
    "ram_status": get_health_status(memory["percentage"]),
    "disk": disk["percentage"],
    "disk_status": get_health_status(disk["percentage"])
}

            print("\n[ SYSTEM INFORMATION ]")
            print("OS          :", system["system"])
            print("Version     :", system["release"])
            print("Architecture:", system["machine"])

            print("\n[ CPU MONITORING ]")
            print(f"CPU Usage   : {cpu}%")
            print("CPU Status  :", get_health_status(cpu))

            print("\n[ MEMORY MONITORING ]")
            print(f"Total RAM   : {memory['total']} GB")
            print(f"Used RAM    : {memory['used']} GB")
            print(f"RAM Usage   : {memory['percentage']}%")
            print("RAM Status  :", get_health_status(
                memory["percentage"]
            ))

            print("\n[ DISK MONITORING ]")
            print(f"Total Disk  : {disk['total']} GB")
            print(f"Used Disk   : {disk['used']} GB")
            print(f"Disk Usage  : {disk['percentage']}%")
            print("Disk Status :", get_health_status(
                disk["percentage"]
            ))

            print("\nUpdated At  :", get_current_time())

            print("\n" + "=" * 50)
            print("Refreshing in 3 seconds...")
            print("Press CTRL + C to stop monitoring")
            print("=" * 50)

            time.sleep(3)

    except KeyboardInterrupt:

        print("\n\nMonitoring stopped.")

    if last_report_data is not None:

        report_path = save_report(last_report_data)

        print("\nSystem report saved successfully!")
        print("Report location:", report_path)

    print("\nThank you for using System Health Monitor!")

if __name__ == "__main__":
    main()
