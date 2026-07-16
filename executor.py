from trajectory import log_step

def execute(choice):
    print("Executor Agent Running...")

    result = {
        "status": "Shipment rerouted",
        "new_carrier": choice["name"],
        "eta": choice["eta"]
    }

    log_step("Executor", choice, result)

    return result