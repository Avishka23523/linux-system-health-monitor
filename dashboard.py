
import csv
import os
import tkinter as tk
from datetime import datetime

import matplotlib
matplotlib.use("TkAgg")

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ==========================================
# CONFIGURATION
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_FILE = os.path.join(
    BASE_DIR, "logs", "monitoring_history.csv"
)

BG = "#0f172a"
CARD_BG = "#1e293b"
PANEL_BG = "#172033"
TEXT = "#f8fafc"
MUTED = "#94a3b8"

CPU_COLOR = "#38bdf8"
RAM_COLOR = "#a78bfa"
DISK_COLOR = "#34d399"

GOOD = "#22c55e"
WARNING = "#f59e0b"
CRITICAL = "#ef4444"


# ==========================================
# DATA FUNCTIONS
# ==========================================

def load_history():

    records = []

    if not os.path.exists(CSV_FILE):
        return records

    try:
        with open(
            CSV_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                try:
                    records.append({
                        "timestamp": row["timestamp"],
                        "cpu": float(row["cpu"]),
                        "ram": float(row["ram"]),
                        "disk": float(row["disk"])
                    })

                except (ValueError, KeyError, TypeError):
                    continue

    except (OSError, csv.Error) as error:
        print("CSV Error:", error)

    return records


def get_status(value):

    if value >= 95:
        return "CRITICAL", CRITICAL

    elif value >= 85:
        return "WARNING", WARNING

    return "GOOD", GOOD


# ==========================================
# DASHBOARD APPLICATION
# ==========================================

class HealthMonitorDashboard:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Linux System Health Monitor | Professional Dashboard"
        )

        self.root.geometry("1250x850")
        self.root.minsize(950, 700)
        self.root.configure(bg=BG)

        self.metric_widgets = {}

        self.create_header()
        self.create_metric_cards()
        self.create_graphs()
        self.create_footer()

        self.refresh_dashboard()


    # ======================================
    # HEADER
    # ======================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg=BG,
            padx=25,
            pady=18
        )

        header.pack(fill="x")

        title = tk.Label(
            header,
            text="SYSTEM HEALTH MONITOR",
            font=("Segoe UI", 22, "bold"),
            fg=TEXT,
            bg=BG
        )

        title.pack(side="left")

        self.refresh_button = tk.Button(
            header,
            text="↻  Refresh",
            command=self.refresh_now,
            font=("Segoe UI", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=9,
            cursor="hand2"
        )

        self.refresh_button.pack(side="right")

        subtitle = tk.Label(
            self.root,
            text="Real-time CPU, Memory and Disk Performance",
            font=("Segoe UI", 10),
            fg=MUTED,
            bg=BG
        )

        subtitle.pack(anchor="w", padx=28)


    # ======================================
    # METRIC CARDS
    # ======================================

    def create_metric_cards(self):

        container = tk.Frame(
            self.root,
            bg=BG,
            padx=20,
            pady=20
        )

        container.pack(fill="x")

        metrics = [
            ("CPU USAGE", CPU_COLOR),
            ("RAM USAGE", RAM_COLOR),
            ("DISK USAGE", DISK_COLOR)
        ]

        for index, (name, color) in enumerate(metrics):

            card = tk.Frame(
                container,
                bg=CARD_BG,
                padx=20,
                pady=18
            )

            card.grid(
                row=0,
                column=index,
                padx=8,
                sticky="nsew"
            )

            container.grid_columnconfigure(
                index,
                weight=1
            )

            tk.Label(
                card,
                text=name,
                font=("Segoe UI", 11, "bold"),
                fg=MUTED,
                bg=CARD_BG
            ).pack(anchor="w")

            value_label = tk.Label(
                card,
                text="-- %",
                font=("Segoe UI", 28, "bold"),
                fg=color,
                bg=CARD_BG
            )

            value_label.pack(anchor="w", pady=8)

            status_label = tk.Label(
                card,
                text="WAITING FOR DATA",
                font=("Segoe UI", 10, "bold"),
                fg=MUTED,
                bg=CARD_BG
            )

            status_label.pack(anchor="w")

            self.metric_widgets[name] = {
                "value": value_label,
                "status": status_label
            }


    # ======================================
    # GRAPHS
    # ======================================

    def create_graphs(self):

        graph_frame = tk.Frame(
            self.root,
            bg=PANEL_BG,
            padx=12,
            pady=10
        )

        graph_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 10)
        )

        self.fig = Figure(
            figsize=(10, 6),
            dpi=100,
            facecolor=PANEL_BG
        )

        self.ax1 = self.fig.add_subplot(311)
        self.ax2 = self.fig.add_subplot(312)
        self.ax3 = self.fig.add_subplot(313)

        self.axes = [
            (self.ax1, "CPU Usage", CPU_COLOR),
            (self.ax2, "RAM Usage", RAM_COLOR),
            (self.ax3, "Disk Usage", DISK_COLOR)
        ]

        self.fig.subplots_adjust(
            left=0.09,
            right=0.97,
            top=0.95,
            bottom=0.12,
            hspace=0.65
        )

        self.canvas = FigureCanvasTkAgg(
            self.fig,
            master=graph_frame
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )


    # ======================================
    # FOOTER
    # ======================================

    def create_footer(self):

        self.footer = tk.Label(
            self.root,
            text="Initializing monitoring...",
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=BG,
            pady=10
        )

        self.footer.pack(fill="x")


    # ======================================
    # UPDATE METRIC CARDS
    # ======================================

    def update_cards(self, latest):

        metrics = [
            ("CPU USAGE", "cpu"),
            ("RAM USAGE", "ram"),
            ("DISK USAGE", "disk")
        ]

        for title, key in metrics:

            value = latest[key]

            status, color = get_status(value)

            widgets = self.metric_widgets[title]

            widgets["value"].config(
                text=f"{value:.1f}%",
                fg=color
            )

            widgets["status"].config(
                text=status,
                fg=color
            )


    # ======================================
    # UPDATE GRAPHS
    # ======================================

    def update_graphs(self, records):

        for ax, title, color in self.axes:

            ax.clear()

            ax.set_facecolor(CARD_BG)

            ax.tick_params(
                colors=MUTED,
                labelsize=8
            )

            ax.set_title(
                title,
                color=TEXT,
                fontsize=10,
                fontweight="bold",
                loc="left"
            )

            ax.set_ylabel(
                "Usage (%)",
                color=MUTED,
                fontsize=8
            )

            ax.set_ylim(0, 100)

            ax.grid(
                True,
                color="#334155",
                alpha=0.7,
                linestyle="--"
            )

            for spine in ax.spines.values():
                spine.set_color("#334155")

            if not records:

                ax.text(
                    0.5,
                    0.5,
                    "No monitoring history available",
                    color=MUTED,
                    ha="center",
                    va="center",
                    transform=ax.transAxes
                )

                continue

            values = [
                record[title.split()[0].lower()]
                for record in records
            ]

            timestamps = [
                record["timestamp"]
                for record in records
            ]

            x = list(range(len(values)))

            ax.plot(
                x,
                values,
                color=color,
                linewidth=2,
                marker="o",
                markersize=3
            )

            ax.fill_between(
                x,
                values,
                0,
                color=color,
                alpha=0.10
            )

            # Show selected timestamp labels
            step = max(1, len(x) // 5)

            positions = list(range(0, len(x), step))

            if len(x) - 1 not in positions:
                positions.append(len(x) - 1)

            ax.set_xticks(positions)

            ax.set_xticklabels(
                [
                    timestamps[i][-8:]
                    for i in positions
                ],
                color=MUTED,
                fontsize=7
            )

        self.canvas.draw_idle()


    # ======================================
    # REFRESH DASHBOARD
    # ======================================

    def refresh_dashboard(self):

        records = load_history()

        recent_records = records[-30:]

        if recent_records:

            latest = recent_records[-1]

            self.update_cards(latest)

            self.update_graphs(recent_records)

            self.footer.config(
                text=(
                    f"Last Updated: "
                    f"{latest['timestamp']}    |    "
                    f"Records: {len(records)}    |    "
                    f"Auto Refresh: 3 seconds"
                )
            )

        else:

            for widgets in self.metric_widgets.values():

                widgets["value"].config(text="-- %")

                widgets["status"].config(
                    text="NO DATA",
                    fg=MUTED
                )

            self.update_graphs([])

            self.footer.config(
                text="Waiting for monitoring data..."
            )

        # Refresh automatically
        self.root.after(
            3000,
            self.refresh_dashboard
        )


    def refresh_now(self):

        records = load_history()

        recent_records = records[-30:]

        if recent_records:

            latest = recent_records[-1]

            self.update_cards(latest)
            self.update_graphs(recent_records)

            self.footer.config(
                text=f"Manually refreshed | {latest['timestamp']}"
            )

        else:

            self.update_graphs([])

            self.footer.config(
                text="No monitoring data available yet."
            )


# ==========================================
# START APPLICATION
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    app = HealthMonitorDashboard(root)

    try:
        root.state("zoomed")
    except tk.TclError:
        pass

    root.mainloop()
