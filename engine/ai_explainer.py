
import os
from dotenv import load_dotenv
import google.generativeai as genai

# ✅ Load .env
load_dotenv()

# ✅ Get key securely
api_key = os.getenv("GEMINI_API_KEY")

# Safety check
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-pro")



def generate_ai_explanation(user, career):
    """
    Generates AI-based explanation using Gemini
    with proper error handling + fallback
    """

    prompt = f"""
You are a career advisor.

User Profile:
- Interests: {user.get("interests")}
- Personality (RIASEC): {user.get("personality")}
- Influence: {user.get("influence")}

Career: {career}

Explain:
1. Why this career fits
2. Strengths
3. Any caution

Keep it short (4 lines max).
"""

    try:
        response = model.generate_content(prompt)

        # ✅ Safe extraction
        if hasattr(response, "text") and response.text:
            return response.text.strip()

        else:
            print("⚠️ Empty response from Gemini")
            return fallback_explanation(user, career)

    except Exception as e:
        print("🔥 Gemini Error:", e)
        return fallback_explanation(user, career)


def fallback_explanation(user, career):
    interests = ", ".join(user.get("interests", []))
    personality = user.get("personality", {})

    dominant = max(personality, key=personality.get)

    return (
        f"Your strong inclination towards {dominant}-type traits and your interest in {interests} "
        f"suggest that {career} is a suitable path. You have the foundational mindset needed, "
        f"but developing advanced skills will improve your success further."
    )

