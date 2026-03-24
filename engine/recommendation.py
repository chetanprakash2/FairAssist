
from data import CAREERS


def calculate_personality_score(user_personality, career_riasec):
    score = 0

    for trait, weight in career_riasec.items():
        user_value = user_personality.get(trait, 0)
        score += user_value * weight

    return score * 6  # weight factor


def calculate_skill_score(user_skills, required_skills):
    user_skills = set(user_skills)
    required_skills = set(required_skills)

    if not required_skills:
        return 0

    overlap = len(user_skills & required_skills)
    total = len(required_skills)

    # normalized score
    score = (overlap / total) * 10

    # bonus for strong overlap
    if overlap >= 2:
        score += 2

    return score


def recommend_careers(user):
    results = []

    for career, details in CAREERS.items():

        personality_score = calculate_personality_score(
            user["personality"], details["riasec"]
        )

        skill_score = calculate_skill_score(
            user["skills"], details["skills"]
        )

        total_score = round(personality_score + skill_score, 2)

        results.append({
            "career": career,
            "score": total_score,
            "category": details.get("category"),
            "difficulty": details.get("difficulty")
        })

    # 🔥 sort by best match
    results.sort(key=lambda x: x["score"], reverse=True)

    return results
