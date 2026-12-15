# Pi Room Monitor

I built a room monitor with a Raspberry Pi 400 and a BME280 sensor.
It measures temperature, humidity, and air pressure and displays live
readings and a 24-hour temperature chart on my iPhone over my local network.

![Live sensor readings and temperature history on my iPhone](screenshots/08-temperature-history-chart-on-iphone-2.png)

## How it works

- The Raspberry Pi communicates with the BME280 over I²C at address `0x77`.
- A systemd timer runs `log_reading.py` every minute, even with the browser closed.
- The logger appends each reading to a local CSV file with a UTC timestamp.
- `dashboard.py` serves live readings, and `temperature_chart.py` graphs the saved history.
- A systemd service starts the dashboard automatically when the Pi boots.

## What I verified

I confirmed the sensor address, checked that the logger saved readings
roughly one minute apart, and opened the dashboard on my iPhone after
rebooting the Pi without manually starting the app. I also saw that the
chart leaves a gap when the Pi is offline.

## Next phase

Send sensor readings to Azure while keeping the local dashboard working.

## Azure IoT Hub

I registered the Raspberry Pi as an IoT device and sent its latest logged
temperature, humidity, and pressure reading to Azure IoT Hub as JSON.
I verified that Azure received the same reading using Azure Cloud Shell.

![First sensor reading received in Azure IoT Hub](screenshots/10-first-pi-reading-in-azure.png)
