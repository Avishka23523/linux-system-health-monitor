
import csv
import os
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "monitoring_history.csv")

FIELDS = [
    "timestamp",
    "os",
    "version",
    "hostname",
    "architecture",
    "processor",
    "cpu_cores",
    "boot_time",
    "cpu",
    "cpu_status",
    "ram_total",
    "ram_used",
    "ram_available",
    "ram",
    "ram_status",
    "disk_total",
    "disk_used",
    "disk_free",
    "disk",
    "disk_status"
]


def migrate_history():
    """Preserve old records and add new CSV columns."""

    if not os.path.exists(LOG_FILE):
        return

    with open(LOG_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        old_fields = reader.fieldnames or []

        if all(field in old_fields for field in FIELDS):
            return

        old_records = list(reader)

    os.makedirs(LOG_DIR, exist_ok=True)

    temp_file = LOG_FILE + ".tmp"

    with open(temp_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()

        for old_record in old_records:
            writer.writerow({
                field: old_record.get(field, "")
                for field in FIELDS
            })

    os.replace(temp_file, LOG_FILE)


def save_history(data):
    """Save monitoring data to CSV."""

    os.makedirs(LOG_DIR, exist_ok=True)

    migrate_history()

    row = {
        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }

    row.update(data)

    file_exists = (
        os.path.exists(LOG_FILE)
        and os.path.getsize(LOG_FILE) > 0
    )

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDS,
            extrasaction="ignore"
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(row)

    return LOG_FILE
