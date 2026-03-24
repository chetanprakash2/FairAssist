
def detect_bias(user):
    """
    Detects external influence and decision bias
    """

    influence = user.get("influence", [])
    personality = user.get("personality", {})

    bias_flags = []

    # 👨‍👩‍👦 External pressure
    if "parents" in influence:
        bias_flags.append("Parental influence detected")

    if "friends" in influence:
        bias_flags.append("Peer influence detected")

    if "social_media" in influence:
        bias_flags.append("Trend-based influence detected")

    # 🧠 low self clarity (weak personality signals)
    avg_personality = sum(personality.values()) / len(personality) if personality else 0

    if avg_personality < 0.4:
        bias_flags.append("Low self-awareness (unclear preferences)")

    # ⚠️ too many influences → confusion
    if len(influence) >= 3:
        bias_flags.append("Too many external influences affecting decision")

    # 🎯 clean decision
    if not bias_flags:
        bias_flags.append("No major bias detected")

    return bias_flags

