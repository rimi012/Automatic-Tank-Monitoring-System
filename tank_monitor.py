
import csv
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

# ==================================
# 1. TANK CONFIGURATION
# ==================================

tank_level = 50

LOW_LEVEL = 30
HIGH_LEVEL = 80

pump_on = False

# Store readings
time_values = []
level_values = []

# ==================================
# 2. CREATE CSV DATA FILE
# ==================================

csv_file = open("tank_data.csv", "w", newline="")

writer = csv.writer(csv_file)

writer.writerow([
    "Time",
    "Tank Level",
    "Pump Status",
    "Alarm"
])

# ==================================
# 3. CREATE VISUAL DASHBOARD
# ==================================

fig, ax = plt.subplots(figsize=(9, 7))

ax.set_xlim(0, 10)
ax.set_ylim(0, 110)

ax.set_title(
    "AUTOMATIC TANK LEVEL MONITORING SYSTEM",
    fontsize=14
)

ax.set_ylabel("Water Level (%)")
ax.set_xticks([])

# Tank outline
tank = Rectangle(
    (3, 5), 4, 90,
    fill=False,
    linewidth=3
)

ax.add_patch(tank)

# Water inside tank
water = Rectangle(
    (3.1, 5), 3.8, tank_level * 0.9
)

ax.add_patch(water)

# Dashboard text
status_text = ax.text(
    5, 103, "",
    ha="center",
    fontsize=11
)

alarm_text = ax.text(
    5, 0, "",
    ha="center",
    fontsize=11
)

# ==================================
# 4. AUTOMATIC CONTROL SYSTEM
# ==================================

def update(frame):

    global tank_level, pump_on

    # Check water level and control pump
    if tank_level <= LOW_LEVEL:
        pump_on = True

    elif tank_level >= HIGH_LEVEL:
        pump_on = False

    # Simulate water movement
    if pump_on:
        tank_level += 3

    else:
        tank_level -= 1

    # Keep level between 0 and 100
    tank_level = max(0, min(100, tank_level))

    # Update water animation
    water.set_height(tank_level * 0.9)

    # Pump status
    if pump_on:
        pump_status = "ON"
    else:
        pump_status = "OFF"

    # Alarm conditions
    if tank_level >= 95:
        alarm = "OVERFLOW WARNING!"

    elif tank_level <= 10:
        alarm = "LOW WATER WARNING!"

    else:
        alarm = "SYSTEM NORMAL"

    # Update dashboard
    status_text.set_text(
        f"Water Level: {tank_level}% | Pump: {pump_status}"
    )

    alarm_text.set_text(alarm)

    # Save readings
    time_values.append(frame + 1)
    level_values.append(tank_level)

    writer.writerow([
        frame + 1,
        tank_level,
        pump_status,
        alarm
    ])

    csv_file.flush()

    print(
        f"Time: {frame + 1}s | "
        f"Level: {tank_level}% | "
        f"Pump: {pump_status} | "
        f"Alarm: {alarm}"
    )

    return water, status_text, alarm_text


# ==================================
# 5. RUN SIMULATION
# ==================================

animation = FuncAnimation(
    fig,
    update,
    frames=100,
    interval=300,
    blit=False,
    repeat=False
)

plt.tight_layout()

try:
    plt.show()

finally:
    csv_file.close()

# ==================================
# 6. DISPLAY FINAL GRAPH
# ==================================

plt.figure(figsize=(10, 5))

plt.plot(
    time_values,
    level_values,
    marker="o",
    label="Tank Water Level"
)

plt.axhline(
    y=LOW_LEVEL,
    linestyle="--",
    label="Low Level Threshold"
)

plt.axhline(
    y=HIGH_LEVEL,
    linestyle="--",
    label="High Level Threshold"
)

plt.xlabel("Time (seconds)")
plt.ylabel("Water Level (%)")

plt.title("Tank Water Level History")

plt.ylim(0, 100)
plt.legend()
plt.grid(True)

plt.show()

print("\nSimulation completed!")
print("Tank readings saved in tank_data.csv")
