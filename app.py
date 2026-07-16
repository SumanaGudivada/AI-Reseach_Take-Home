import json

from workflow import app

with open("data.json") as f:
    alert = json.load(f)

initial_state = {
    "alert": alert,
    "plan": {},
    "choice": {},
    "result": {}
}

result = app.invoke(initial_state)

print("\nFINAL STATE\n")

print(result)