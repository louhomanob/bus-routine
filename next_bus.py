import json
from datetime import datetime

with open("routine.json") as f:
    times = sorted(sum(json.load(f).values(), []))
now = datetime.now().strftime("%H:%M")
print(next((t for t in times if t > now), "no more bus today, start walking"))
