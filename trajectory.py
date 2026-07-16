import json
import os

LOG_FILE = "trajectory.json"

def log_step(node, input_data, output_data):
    entry = {
        "node": node,
        "input": input_data,
        "output": output_data
    }

    logs = []

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                logs = json.load(f)
            except:
                logs = []

    logs.append(entry)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)