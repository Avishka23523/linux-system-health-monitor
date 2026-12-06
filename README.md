
# Linux System Health Monitor

A Python-based system monitoring tool that tracks
CPU, RAM, and disk usage in real time.

## Features

- Real-time CPU monitoring
- RAM usage monitoring
- Disk space monitoring
- System information detection
- GOOD / WARNING / CRITICAL health status
- Automatic system health report generation
- Cross-platform disk monitoring

## Technologies Used

- Python 3
- psutil
- Git
- Linux / Windows

## Installation

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Navigate to the project:

    cd Linux-System-Health-Monitor

Create virtual environment:

    python -m venv .venv

Activate on Windows:

    .venv\Scripts\activate

Activate on Linux:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Run the application:

    python main.py

## Project Structure

    Linux-System-Health-Monitor/
    |
    |-- main.py
    |-- system_monitor.py
    |-- report_generator.py
    |-- requirements.txt
    |-- README.md
    |-- .gitignore
    |
    |-- reports/

## Health Status Levels

- GOOD: Below 85%
- WARNING: 85% - 94.9%
- CRITICAL: 95% and above

## Author

IT Undergraduate Student

## License

MIT License
