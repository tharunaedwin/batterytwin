
def calculate_battery_risk(
    battery_temperature,
    ambient_temperature,
    acceleration
):
    """
    Simple demonstration model for battery thermal risk.
    Thresholds are illustrative, not validated battery limits.
    """

    if battery_temperature >= 50:
        risk = "high"

    elif battery_temperature >= 40:
        risk = "medium"

    else:
        risk = "low"

    # Add context from the operating environment
    if ambient_temperature >= 40 and risk == "low":
        risk = "medium"

    if acceleration >= 3 and risk == "low":
        risk = "medium"

    if risk == "high":
        recommendation = (
            "Check battery temperature and "
            "schedule a diagnostic if it persists."
        )

    elif risk == "medium":
        recommendation = (
            "Monitor battery temperature "
            "and driving conditions."
        )

    else:
        recommendation = (
            "No immediate thermal warning "
            "from this demonstration model."
        )

    return {
        "thermal_risk": risk,
        "maintenance_recommendation": recommendation
    }
