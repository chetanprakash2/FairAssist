
from data import CAREERS


def generate_reason(user, career):
    """
    Generates personalized explanation for recommendation
    """

    reasons = []

    user_skills = set(user.get("skills", []))
    career_data = CAREERS[career]

    required_skills = set(career_data.get("skills", []))
    riasec = career_data.get("riasec", {})
    category = career_data.get("category", "")

    # 🧠 Skill match reasoning
    matched_skills = user_skills & required_skills

    if matched_skills:
        reasons.append(
            f"You already have relevant skills like {', '.join(list(matched_skills)[:3])}"
        )
    else:
        reasons.append(
            "This career introduces new skill areas you can develop"
        )

    # 🎯 Personality reasoning
    strong_traits = []

    for trait, weight in riasec.items():
        if user.get("personality", {}).get(trait, 0) > 0.6:
            strong_traits.append(trait)

    if strong_traits:
        reasons.append(
            f"Your personality aligns with traits like {', '.join(strong_traits)}"
        )

    # 📂 Category reasoning
    reasons.append(f"This career falls under {category}, matching your interests")

    return reasons
