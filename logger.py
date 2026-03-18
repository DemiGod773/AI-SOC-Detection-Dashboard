import json
import os

FILE = "events.json"

def save_event(event):
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            json.dump([], f)

    with open(FILE, "r") as f:
        data = json.load(f)

    data.append(event)

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_events():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)