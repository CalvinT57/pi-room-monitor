from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

import board
from temperature_chart import temperature_chart
from adafruit_bme280.basic import Adafruit_BME280_I2C

sensor = Adafruit_BME280_I2C(board.I2C(), address=0x77)

class Dashboard(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return

        temp_f = sensor.temperature * 9 / 5 + 32
        now = datetime.now().astimezone().strftime("%I:%M:%S %p %Z")
        page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="refresh" content="60">
  <title>Pi Room Monitor</title>
</head>
<body style="font: 20px system-ui; padding: 24px">
  <h1>Pi Room Monitor</h1>
  <p><strong>Temperature:</strong> {temp_f:.1f} °F</p>
  <p><strong>Humidity:</strong> {sensor.relative_humidity:.1f}%</p>
  <p><strong>Pressure:</strong> {sensor.pressure:.1f} hPa</p>
  <p>Last read: {now}</p>
  <p>Refreshes every 60 seconds</p>
{temperature_chart()}
</body>
</html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(page.encode("utf-8"))

print("Dashboard running at http://pi400.local:8000", flush=True)
HTTPServer(("0.0.0.0", 8000), Dashboard).serve_forever()
