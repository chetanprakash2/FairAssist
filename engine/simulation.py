
def simulate(score):
    """
    Simulates career outcome based on score
    """

    # 🎯 success probability (non-linear scaling)
    if score >= 14:
        success_probability = 85
    elif score >= 11:
        success_probability = 70
    elif score >= 8:
        success_probability = 55
    else:
        success_probability = 35

    # 😓 stress level
    if score < 7:
        stress = "High"
    elif score < 11:
        stress = "Moderate"
    else:
        stress = "Low"

    # 📈 growth potential
    if score >= 13:
        growth = "High"
    elif score >= 9:
        growth = "Medium"
    else:
        growth = "Low"

    return {
        "success_probability": f"{success_probability}%",
        "stress_level": stress,
        "growth_potential": growth
    }
