import csv
from datetime import datetime, timezone
from pathlib import Path

import board
from adafruit_bme280.basic import Adafruit_BME280_I2C

sensor = Adafruit_BME280_I2C(board.I2C(), address=0x77)
temp_f = sensor.temperature * 9 / 5 + 32
reading = [
    datetime.now(timezone.utc).isoformat(timespec="seconds"),
    f"{temp_f:.1f}",
    f"{sensor.relative_humidity:.1f}",
    f"{sensor.pressure:.1f}",
]

log = Path(__file__).with_name("readings.csv")
with log.open("a", newline="") as file:
    writer = csv.writer(file)
    if file.tell() == 0:
        writer.writerow(["timestamp_utc", "temperature_f", "humidity_pct", "pressure_hpa"])
    writer.writerow(reading)
