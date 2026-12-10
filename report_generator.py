
import os
import json

from datetime import datetime


def save_report(data):
    """Generate TXT and JSON system health reports."""

    report_dir = "reports"
    os.makedirs(report_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    txt_path = os.path.join(
        report_dir,
        f"system_report_{timestamp}.txt"
    )

    json_path = os.path.join(
        report_dir,
        f"system_report_{timestamp}.json"
    )

    report_data = {
        "generated_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "system": {
            "os": data["os"],
            "version": data["version"]
        },
        "cpu": {
            "usage": data["cpu"],
            "status": data["cpu_status"]
        },
        "memory": {
            "usage": data["ram"],
            "status": data["ram_status"]
        },
        "disk": {
            "usage": data["disk"],
            "status": data["disk_status"]
        }
    }

    # Generate TXT report
    with open(txt_path, "w", encoding="utf-8") as file:

        file.write("=" * 55 + "\n")
        file.write("       SYSTEM HEALTH MONITOR REPORT\n")
        file.write("=" * 55 + "\n\n")

        file.write("SYSTEM INFORMATION\n")
        file.write(f"Operating System: {data['os']}\n")
        file.write(f"Version: {data['version']}\n\n")

        file.write("CPU INFORMATION\n")
        file.write(f"CPU Usage: {data['cpu']}%\n")
        file.write(f"CPU Status: {data['cpu_status']}\n\n")

        file.write("MEMORY INFORMATION\n")
        file.write(f"RAM Usage: {data['ram']}%\n")
        file.write(f"RAM Status: {data['ram_status']}\n\n")

        file.write("DISK INFORMATION\n")
        file.write(f"Disk Usage: {data['disk']}%\n")
        file.write(f"Disk Status: {data['disk_status']}\n\n")

        file.write(
            f"Generated At: {report_data['generated_at']}\n"
        )

        file.write("\nREPORT GENERATED SUCCESSFULLY\n")

    # Generate JSON report
    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)

    return txt_path


