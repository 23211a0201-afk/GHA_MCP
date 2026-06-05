from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# -------------------------
# CORS (Frontend connection)
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# MCP GENERATOR HEALTH API
# -------------------------
@app.post("/analyze")
def analyze(data: dict):

    # -------------------------
    # INPUTS
    # -------------------------
    voltage = float(data.get("voltage", 0))
    current = float(data.get("current", 0))
    rpm = float(data.get("rpm", 0))

    # -------------------------
    # CALCULATIONS
    # -------------------------
    power = voltage * current
    efficiency_score = (rpm / 1500) * 100
    load_factor = (power / 5000) * 100

    # -------------------------
    # MCP HEALTH LOGIC
    # -------------------------
    if voltage == 0 or current == 0 or rpm == 0:
        status = "❌ Invalid Input"
        message = "Missing or zero values detected"
        suggestion = "Please enter valid generator readings"

    elif power > 6000 or efficiency_score < 50:
        status = "🔴 Critical Fault"
        message = "Severe overload or low efficiency detected"
        suggestion = "Immediate maintenance required"

    elif power > 4000 or efficiency_score < 70:
        status = "🟠 Warning"
        message = "Generator under stress"
        suggestion = "Monitor load and cooling system"

    else:
        status = "🟢 Healthy"
        message = "Generator operating normally"
        suggestion = "No action required"

    # -------------------------
    # FINAL RESPONSE
    # -------------------------
    return {
        "status": status,
        "message": message,
        "suggestion": suggestion,
        "analysis": {
            "input": {
                "voltage": voltage,
                "current": current,
                "rpm": rpm
            },
            "computed": {
                "power_watts": power,
                "efficiency_score": round(efficiency_score, 2),
                "load_factor_percent": round(load_factor, 2)
            }
        }
    }