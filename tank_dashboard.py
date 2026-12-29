
import tkinter as tk
from tkinter import ttk
import csv
from datetime import datetime

# ==========================================
# 1. SYSTEM CONFIGURATION
# ==========================================

tank_level = 50
LOW_LEVEL = 30
HIGH_LEVEL = 80

pump_on = False
running = False
simulation_time = 0
after_id = None

# ==========================================
# 2. MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("Industrial Tank Monitoring System")
root.geometry("950x650")
root.configure(bg="#172333")
root.resizable(False, False)

# Colours
BG = "#172333"
PANEL = "#223449"
TEXT = "#F1F5F9"
BLUE = "#2196F3"
GREEN = "#22C55E"
RED = "#EF4444"
ORANGE = "#F59E0B"

# ==========================================
# 3. HEADER
# ==========================================

header = tk.Label(
    root,
    text="INDUSTRIAL TANK MONITORING SYSTEM",
    font=("Arial", 20, "bold"),
    bg=BG,
    fg=TEXT
)
header.pack(pady=18)

subtitle = tk.Label(
    root,
    text="AUTOMATED LEVEL CONTROL AND PUMP MONITORING",
    font=("Arial", 10),
    bg=BG,
    fg="#94A3B8"
)
subtitle.pack()

# ==========================================
# 4. MAIN DASHBOARD AREA
# ==========================================

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=25, pady=20)

# Left panel - Tank
tank_panel = tk.Frame(main, bg=PANEL, width=400, height=430)
tank_panel.pack(side="left", fill="both", expand=True, padx=10)
tank_panel.pack_propagate(False)

tk.Label(
    tank_panel,
    text="WATER STORAGE TANK",
    font=("Arial", 13, "bold"),
    bg=PANEL,
    fg=TEXT
).pack(pady=15)

canvas = tk.Canvas(
    tank_panel,
    width=280,
    height=300,
    bg=PANEL,
    highlightthickness=0
)
canvas.pack()

# Tank outline
canvas.create_rectangle(
    75, 30, 205, 270,
    outline=TEXT,
    width=4
)

# Water shape
water = canvas.create_rectangle(
    79, 150, 201, 266,
    fill=BLUE,
    outline=""
)

# Level markings
for level in range(0, 101, 20):
    y = 266 - (level * 2.36)

    canvas.create_line(
        210, y, 225, y,
        fill=TEXT
    )

    canvas.create_text(
        245, y,
        text=f"{level}%",
        fill=TEXT,
        font=("Arial", 9)
    )

# ==========================================
# 5. RIGHT PANEL - SYSTEM STATUS
# ==========================================

status_panel = tk.Frame(main, bg=PANEL, width=420, height=430)
status_panel.pack(side="right", fill="both", expand=True, padx=10)
status_panel.pack_propagate(False)

tk.Label(
    status_panel,
    text="LIVE SYSTEM STATUS",
    font=("Arial", 13, "bold"),
    bg=PANEL,
    fg=TEXT
).pack(pady=15)

# Water percentage
level_label = tk.Label(
    status_panel,
    text="50%",
    font=("Arial", 35, "bold"),
    bg=PANEL,
    fg=BLUE
)
level_label.pack(pady=10)

tk.Label(
    status_panel,
    text="CURRENT WATER LEVEL",
    font=("Arial", 10),
    bg=PANEL,
    fg="#94A3B8"
).pack()

# Pump indicator
pump_label = tk.Label(
    status_panel,
    text="PUMP: OFF",
    font=("Arial", 17, "bold"),
    bg=PANEL,
    fg=RED
)
pump_label.pack(pady=25)

# Alarm indicator
alarm_label = tk.Label(
    status_panel,
    text="SYSTEM NORMAL",
    font=("Arial", 14, "bold"),
    bg=PANEL,
    fg=GREEN
)
alarm_label.pack(pady=10)

# Time indicator
time_label = tk.Label(
    status_panel,
    text="Simulation Time: 0 seconds",
    font=("Arial", 10),
    bg=PANEL,
    fg=TEXT
)
time_label.pack(pady=15)

# ==========================================
# 6. DATA LOGGING
# ==========================================

def log_data():

    with open("tank_data.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            simulation_time,
            tank_level,
            "ON" if pump_on else "OFF",
            alarm_label.cget("text")
        ])


# Create CSV header if file does not exist
try:
    with open("tank_data.csv", "x", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Date and Time",
            "Simulation Time",
            "Tank Level (%)",
            "Pump Status",
            "Alarm"
        ])

except FileExistsError:
    pass

# ==========================================
# 7. UPDATE DASHBOARD
# ==========================================

def update_dashboard():

    # Update tank water
    bottom = 266
    top = bottom - (tank_level * 2.36)

    canvas.coords(
        water,
        79, top, 201, bottom
    )

    # Update percentage
    level_label.config(
        text=f"{tank_level}%"
    )

    # Pump status
    if pump_on:
        pump_label.config(
            text="PUMP: ON",
            fg=GREEN
        )
    else:
        pump_label.config(
            text="PUMP: OFF",
            fg=RED
        )

    # Alarm conditions
    if tank_level >= 95:
        alarm_label.config(
            text="OVERFLOW WARNING!",
            fg=RED
        )

    elif tank_level <= 10:
        alarm_label.config(
            text="LOW WATER WARNING!",
            fg=ORANGE
        )

    else:
        alarm_label.config(
            text="SYSTEM NORMAL",
            fg=GREEN
        )

    time_label.config(
        text=f"Simulation Time: {simulation_time} seconds"
    )


# ==========================================
# 8. AUTOMATIC PUMP CONTROL
# ==========================================

def simulate():

    global tank_level, pump_on
    global simulation_time, after_id

    if not running:
        return

    # Pump control using two thresholds
    if tank_level <= LOW_LEVEL:
        pump_on = True

    elif tank_level >= HIGH_LEVEL:
        pump_on = False

    # Simulate water movement
    if pump_on:
        tank_level += 3
    else:
        tank_level -= 1

    # Keep tank level within limits
    tank_level = max(0, min(100, tank_level))

    simulation_time += 1

    # Update interface and save data
    update_dashboard()
    log_data()

    # Run again after 500 milliseconds
    after_id = root.after(500, simulate)


# ==========================================
# 9. BUTTON FUNCTIONS
# ==========================================

def start_system():

    global running, after_id

    if not running:
        running = True
        simulate()


def stop_system():

    global running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None


def reset_system():

    global tank_level, pump_on
    global simulation_time

    stop_system()

    tank_level = 50
    pump_on = False
    simulation_time = 0

    update_dashboard()


# ==========================================
# 10. CONTROL BUTTONS
# ==========================================

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=12)

start_button = tk.Button(
    button_frame,
    text="START",
    command=start_system,
    bg=GREEN,
    fg="white",
    font=("Arial", 11, "bold"),
    width=14,
    relief="flat",
    cursor="hand2"
)
start_button.grid(row=0, column=0, padx=12)

stop_button = tk.Button(
    button_frame,
    text="STOP",
    command=stop_system,
    bg=RED,
    fg="white",
    font=("Arial", 11, "bold"),
    width=14,
    relief="flat",
    cursor="hand2"
)
stop_button.grid(row=0, column=1, padx=12)

reset_button = tk.Button(
    button_frame,
    text="RESET",
    command=reset_system,
    bg=ORANGE,
    fg="white",
    font=("Arial", 11, "bold"),
    width=14,
    relief="flat",
    cursor="hand2"
)
reset_button.grid(row=0, column=2, padx=12)

# ==========================================
# 11. FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="Python Simulation | Automatic Level Control | Data Logging",
    font=("Arial", 9),
    bg=BG,
    fg="#94A3B8"
)
footer.pack(pady=12)

# Initial display
update_dashboard()

# Start application
root.mainloop()
