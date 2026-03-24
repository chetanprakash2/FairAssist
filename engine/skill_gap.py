
from data import CAREERS


def get_skill_gap(user_skills, career):
    """
    Returns detailed skill gap analysis:
    - missing skills
    - matched skills
    - readiness level
    """

    user_skills = set(user_skills)
    required_skills = set(CAREERS[career]["skills"])

    matched = list(user_skills & required_skills)
    missing = list(required_skills - user_skills)

    # 📊 readiness calculation
    if not required_skills:
        readiness = "Unknown"
    else:
        ratio = len(matched) / len(required_skills)

        if ratio >= 0.75:
            readiness = "High"
        elif ratio >= 0.4:
            readiness = "Medium"
        else:
            readiness = "Low"

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "readiness": readiness
    }
