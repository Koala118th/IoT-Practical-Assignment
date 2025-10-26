import sqlite3
import serial
import time

# === CONFIGURATION ===
SERIAL_PORT = 'COM3'   # Change this to your port, e.g. '/dev/ttyUSB0' on Linux
BAUD_RATE = 9600

# === DATABASE SETUP ===
conn = sqlite3.connect('database.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS sensors (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    soil_moist REAL,
                    air_moist REAL,
                    air_heat REAL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )''')
conn.commit()

# === SERIAL SETUP ===
ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
time.sleep(2)  # wait for Arduino to initialize

print("Reading from Arduino and saving to database...")

try:
    while True:
        line = ser.readline().decode('utf-8').strip()
        print("Received:", line)

        # Expected format:  e.g. "45.6,60.2,29.8"
        try:
            soil_moist, air_moist, air_heat = map(float, line.split(','))
            cursor.execute("INSERT INTO sensors (soil_moist, air_moist, air_heat) VALUES (?, ?, ?)",
                           (soil_moist, air_moist, air_heat))
            conn.commit()
            print("Inserted into database.")
        except Exception as e:
            print("Invalid data or error:", e)

except KeyboardInterrupt:
    print("Stopped by user.")
finally:
    ser.close()
    conn.close()
