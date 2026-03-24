
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models import UserInput

from engine.ai_explainer import generate_ai_explanation
from engine.recommendation import recommend_careers
from engine.skill_gap import get_skill_gap
from engine.roadmap import get_roadmap
from engine.simulation import simulate
from engine.bias import detect_bias
from engine.explanation import generate_reason
from engine.interest_mapper import map_interests_to_skills


app = FastAPI(title="FairAssist API")

# ✅ CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_confidence(score):
    if score >= 14:
        return "High"
    elif score >= 10:
        return "Medium"
    return "Low"


@app.get("/")
def home():
    return {"message": "FairAssist API Running 🚀"}


@app.post("/analyze")
def analyze(user: UserInput):
    user_data = user.dict()

    # 🔗 map interests → skills
    mapped_skills = map_interests_to_skills(user_data["interests"])
    user_data["skills"] = mapped_skills

    # 🎯 get ranked careers
    recommendations = recommend_careers(user_data)

    # 🔥 take only top 3 (precision)
    top_careers = recommendations[:3]

    results = []

    for item in top_careers:
        career = item["career"]
        score = item["score"]

        results.append({
            "career": career,
            "score": score,
            "confidence": get_confidence(score),
            "category": item["category"],
            "difficulty": item["difficulty"],
            "reason": generate_ai_explanation(user_data, career),
            "skill_gap": get_skill_gap(user_data["skills"], career),
            "roadmap": get_roadmap(career),
            "simulation": simulate(score),
            "bias": detect_bias(user_data)
        })

    return {
        "results": results,
        "total_recommendations": len(recommendations)
    }

