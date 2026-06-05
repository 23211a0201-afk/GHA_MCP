def health_check(temp, voltage, vibration):

    if temp > 100:
        return "Critical Temperature"

    elif vibration > 20:
        return "High Vibration"

    elif voltage < 200:
        return "Low Voltage"

    else:
        return "Healthy"


def maintenance_advice(status):

    if status == "Critical Temperature":
        return "Stop generator and inspect cooling system"

    elif status == "High Vibration":
        return "Check bearings and shaft alignment"

    elif status == "Low Voltage":
        return "Inspect electrical connections"

    else:
        return "No maintenance required"