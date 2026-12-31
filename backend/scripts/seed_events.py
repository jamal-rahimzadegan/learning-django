import subprocess

raw = input("Number of events to create [10]: ").strip()
count = raw if raw.isdigit() else "10"
subprocess.run(
    ["uv", "run", "python", "manage.py", "seed_events", "--count", count],
    check=True,
)