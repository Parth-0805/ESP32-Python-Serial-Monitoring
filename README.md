# ESP32 Python Serial Monitoring

A sensor data acquisition and monitoring project integrating ESP32 firmware with Python-based serial communication, CSV data logging and graphical visualisation.

## Project Overview

The ESP32 collects sensor readings and transmits them through serial communication in CSV format.

A Python application receives the incoming data using PySerial and stores the readings in a CSV file. Another Python script reads the recorded data and generates graphical representations using Matplotlib.

## System Architecture

**ESP32 → Serial Communication → Python (PySerial) → CSV Data Logging → Matplotlib Visualisation**

## Technologies Used

- ESP32 DevKit
- Embedded C/C++ (Arduino framework)
- PlatformIO
- Wokwi Simulator
- Python
- PySerial
- CSV
- Matplotlib

## Features

- ESP32 sensor data acquisition.
- Serial communication between ESP32 and Python.
- Python-based serial data reception.
- Automatic CSV data logging.
- Graphical visualisation of recorded readings.
- Separate plots for:
  - Temperature
  - Humidity
  - Voltage

## Project Structure

```text
ESP32_Python_Serial/
│
├── src/
│   └── main.cpp
│
├── include/
├── lib/
├── test/
│
├── receiver.py
├── plot_data.py
├── sensor_data.csv
├── requirements.txt
├── platformio.ini
├── diagram.json
├── wokwi.toml
├── .gitignore
└── README.md
```

## How It Works

### 1. ESP32 Firmware

The ESP32 generates sensor readings and transmits them through serial communication in CSV format.

### 2. Python Serial Receiver

The `receiver.py` script uses PySerial to receive the incoming data from the ESP32.

### 3. Data Logging

The received readings are stored in `sensor_data.csv` for later analysis.

### 4. Data Visualisation

The `plot_data.py` script reads the CSV file using Python and generates graphs using Matplotlib.

## Setup and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/Parth-0805/ESP32-Python-Serial-Monitoring.git
cd ESP32-Python-Serial-Monitoring
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run ESP32 Firmware

- Open the project using VS Code with PlatformIO installed.
- Build and run the ESP32 firmware using the Wokwi simulator.

### 4. Start Python Serial Receiver

```bash
python receiver.py
```

### 5. Generate Graphs

After collecting sensor readings, run:

```bash
python plot_data.py
```

## Learning Outcomes

- ESP32 serial communication.
- Python and embedded system integration.
- Serial data reception using PySerial.
- CSV-based data logging.
- Reading and processing structured data.
- Data visualisation using Matplotlib.
- Understanding an end-to-end sensor monitoring pipeline.

## Future Improvements

- Integrate physical sensors.
- Introduce live graphical monitoring.
- Add timestamps to sensor records.
- Implement configurable threshold alerts.
- Store and analyse larger datasets.

## Author

Electrical Engineering Student | Embedded Systems and IoT Projects