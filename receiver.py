import serial
import csv

ser = serial.serial_for_url(
    'rfc2217://localhost:4000',
    baudrate=115200,
    timeout=2
)

file = open("sensor_data.csv", "w", newline="")
writer = csv.writer(file)

writer.writerow(["Temperature", "Humidity", "Voltage"])

print("Waiting for ESP32 data...")

while True:
    data = ser.readline().decode('utf-8').strip()

    if data:
        print("Received:", data)

        values = data.split(",")
        writer.writerow(values)
        file.flush()
        