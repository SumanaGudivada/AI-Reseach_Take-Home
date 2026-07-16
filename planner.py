from trajectory import log_step

def planner(alert):
    print("Planner Agent Running...")

    output = {
        "priority": "High",
        "goal": "Find an alternate carrier",
        "location": alert["location"]
    }

    log_step("Planner", alert, output)

    return output