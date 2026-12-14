import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path


def temperature_chart():
    now = datetime.now(timezone.utc)
    start = now - timedelta(hours=24)
    points = []
    log = Path(__file__).with_name("readings.csv")

    if log.exists():
        with log.open(newline="") as file:
            for row in csv.DictReader(file):
                try:
                    when = datetime.fromisoformat(row["timestamp_utc"])
                    temp = float(row["temperature_f"])
                    if start <= when <= now:
                        points.append((when, temp))
                except (KeyError, TypeError, ValueError):
                    continue

    if not points:
        return "<h2>Temperature: last 24 hours</h2><p>No readings yet.</p>"

    points.sort()
    low = min(temp for _, temp in points)
    high = max(temp for _, temp in points)
    floor, ceiling = low - 0.5, high + 0.5
    line, dots = [], []
    previous = None

    for when, temp in points:
        x = 52 + 294 * (when - start).total_seconds() / 86400
        y = 16 + 110 * (ceiling - temp) / (ceiling - floor)
        gap = previous is None or when - previous > timedelta(minutes=3)
        line.append(f"{'M' if gap else 'L'}{x:.1f},{y:.1f}")
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.5"/>')
        previous = when

    return f"""
    <h2>Temperature: last 24 hours</h2>
    <svg viewBox="0 0 360 156" style="width:100%;max-width:600px"
         role="img" aria-label="Temperature history in degrees Fahrenheit">
      <path d="M52 16V126H346" fill="none" stroke="#aaa"/>
      <g font-size="11">
        <text x="0" y="20">{ceiling:.1f}°F</text>
        <text x="0" y="128">{floor:.1f}°F</text>
        <text x="52" y="146">24 hours ago</text>
        <text x="346" y="146" text-anchor="end">Now</text>
      </g>
      <path d="{' '.join(line)}" fill="none" stroke="#2563eb" stroke-width="2"/>
      <g fill="#2563eb">{''.join(dots)}</g>
    </svg>
    <p>Low: {low:.1f} °F · High: {high:.1f} °F · {len(points)} readings</p>
    """
