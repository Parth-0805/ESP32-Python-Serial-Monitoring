import csv
import matplotlib.pyplot as plt

temperature = []
humidity = []
voltage = []

with open("sensor_data.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        temperature.append(float(row["Temperature"]))
        humidity.append(float(row["Humidity"]))
        voltage.append(float(row["Voltage"]))


plt.subplot(3, 1, 1)
plt.plot(temperature)
plt.title("Temperature Readings")
plt.ylabel("Temperature (°C)")

plt.subplot(3, 1, 2)
plt.plot(humidity)
plt.title("Humidity Readings")
plt.ylabel("Humidity (%)")

plt.subplot(3, 1, 3)
plt.plot(voltage)
plt.title("Voltage Readings")
plt.xlabel("Sample Number")
plt.ylabel("Voltage (V)")

plt.tight_layout()
plt.show()