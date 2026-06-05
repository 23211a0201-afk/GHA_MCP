from mcpserver import health_check
from mcpserver import maintenance_advice
from database import collection

print("=== Generator Health AI Agent ===")

temp = float(input("Temperature: "))
voltage = float(input("Voltage: "))
vibration = float(input("Vibration: "))

status = health_check(temp, voltage, vibration)
advice = maintenance_advice(status)

print("\nGenerator Status:", status)
print("Recommendation:", advice)

collection.insert_one({
    "temperature": temp,
    "voltage": voltage,
    "vibration": vibration,
    "status": status,
    "recommendation": advice
})

print("\nData saved to MongoDB")