from llm import ask_gemini
from trajectory import log_step
carriers = [
    {"name": "UPS", "eta": 2, "cost": 100},
    {"name": "DHL", "eta": 1, "cost": 120},
    {"name": "USPS", "eta": 6, "cost": 70}
]

def decision(plan):
    print("Decision Agent Running...")

    best = min(carriers, key=lambda x: x["eta"])
    log_step("Decision", plan, best)
    return best