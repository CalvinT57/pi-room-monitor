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

## Logger pause and recovery test

I paused the scheduled logger while keeping the dashboard online. The live temperature and “Last read” time kept updating, but the history chart stayed at 23 readings. After I restarted the timer, the chart reached 25 readings.

To repeat the test, note the chart count, then run these commands on the Pi:

```bash
sudo systemctl stop pi-room-logger.timer
systemctl is-active pi-room-logger.timer
```

Wait two to three minutes and refresh the dashboard. Compare the live timestamp with the chart count. Then start the logger again:

```bash
sudo systemctl start pi-room-logger.timer
```

Refresh after the next scheduled reading and check that the chart is collecting new samples again.

![Logger paused: chart stays at 23 readings](screenshots/02-dashboard-logger-paused.png)
![Logger restarted: chart reaches 25 readings](screenshots/03-dashboard-recovered.png)

## Remote Access Over 5G

I turned off Wi-Fi on my iPhone and opened the Pi dashboard over 5G using Tailscale. The dashboard showed a fresh sensor reading and the full 24-hour temperature chart.

![Pi Room Monitor on an iPhone over 5G](screenshots/remote-access/05-dashboard-over-cellular.png)

## Sensor Failure and Recovery

I simulated a sensor failure to see what the dashboard would show. It kept the last good reading visible, marked it as stale, and showed how old it was. When fresh readings returned, the warning cleared. I also verified that the service logs recorded both events.

- [Normal dashboard](screenshots/remote-access/01-dashboard-fresh.png)
- [Stale reading warning](screenshots/remote-access/02-stale-alert.png)
- [Dashboard after recovery](screenshots/remote-access/03-stale-alert-recovered.png)
- [Failure and recovery logs](screenshots/remote-access/04-sensor-failure-and-recovery-logs.png)

## Azure IoT Hub

I registered the Raspberry Pi as an IoT device and sent its latest logged
temperature, humidity, and pressure reading to Azure IoT Hub as JSON.
I verified that Azure received the same reading using Azure Cloud Shell.

![First sensor reading received in Azure IoT Hub](screenshots/10-first-pi-reading-in-azure.png)

A separate systemd timer sends the latest logged reading to Azure every
five minutes. The local dashboard and CSV logger run independently.

### 11. Automatic Azure readings

Azure Cloud Shell received two readings from the Pi five minutes apart.

![Two Raspberry Pi telemetry messages five minutes apart in Azure Cloud Shell](screenshots/11-azure-automatic-readings.png)

### 12. Azure uploads after reboot

After rebooting, I checked the journal for the current boot. It showed a
successful Azure upload, and the timer listed its next run.

![Successful Azure upload and next timer run after a Pi reboot](screenshots/12-azure-upload-after-reboot.png)
