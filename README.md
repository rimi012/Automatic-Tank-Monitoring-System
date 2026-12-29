
# Automatic Tank Level Monitoring and Pump Control System

## Project Overview

This project simulates an automated water tank monitoring and pump control system using Python.

The system monitors the water level and automatically controls the pump based on predefined low-level and high-level thresholds.

## Features

- Automatic pump ON/OFF control
- Tank water-level simulation
- Graphical tank monitoring dashboard using Tkinter
- High-level and low-level alarm conditions
- Real-time monitoring of pump status
- CSV-based data logging
- Start, Stop and Reset controls

## Technologies Used

- Python
- Tkinter
- CSV
- DateTime

## Working Principle

1. The tank starts with an initial water level of 50%.
2. When the water level falls to 30% or below, the pump switches ON.
3. Water level increases while the pump is running.
4. When the water level reaches 80% or above, the pump switches OFF.
5. The dashboard displays the current water level and pump status.
6. Monitoring readings are stored in a CSV file.

## Control Parameters

| Parameter | Value |
|---|---:|
| Initial water level | 50% |
| Low-level threshold | 30% |
| High-level threshold | 80% |
| Pump filling rate | 3% per cycle |
| Water reduction rate | 1% per cycle |


## Dashboard Preview

![Automatic Tank Monitoring Dashboard](<img width="1175" height="850" alt="Screenshot 2026-12-29 145136" src="https://github.com/user-attachments/assets/4ff2b4f3-cd8e-4b2b-b528-713e3b879123" />
)


<h2 align="center">Dashboard Preview</h2>

<p align="center">
  <img src="screenshots/dashboard.png" width="750">
</p>



## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Run:

```bash
python tank_monitor.py
```

## Future Improvements

- Historical trend graphs
- Sensor fault detection
- PLC ladder logic implementation
- SCADA integration

## Project Type

Educational software simulation of an industrial tank monitoring and pump control system.

**Note:** This project uses simulated tank readings and pump behaviour. It is not connected to physical industrial equipment.
