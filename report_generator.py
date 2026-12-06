
import os
from datetime import datetime


def save_report(data):

    # Create reports folder
    os.makedirs("reports", exist_ok=True)

    filename = datetime.now().strftime(
        "system_report_%Y%m%d_%H%M%S.txt"
    )

    filepath = os.path.join("reports", filename)

    with open(filepath, "w", encoding="utf-8") as file:

        file.write("=" * 45 + "\n")
        file.write("LINUX SYSTEM HEALTH MONITOR REPORT\n")
        file.write("=" * 45 + "\n\n")

        file.write("SYSTEM INFORMATION\n")
        file.write(f"OS: {data['os']}\n")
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

        file.write(f"Generated At: {datetime.now()}\n")
        file.write("\nREPORT GENERATED SUCCESSFULLY\n")

    return filepath
