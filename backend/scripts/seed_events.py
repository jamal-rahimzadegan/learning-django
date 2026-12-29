import subprocess
import sys

raw = input("Number of events to create [1000]: ").strip()
count = raw if raw.isdigit() else "1000"
subprocess.run(
    ["uv", "run", "python", "manage.py", "seed_events", "--count", count],
    check=True,
)