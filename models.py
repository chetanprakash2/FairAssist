
from pydantic import BaseModel, Field
from typing import List, Dict, Optional


class UserInput(BaseModel):
    # 🎯 User selects interests (NOT skills)
    interests: List[str] = Field(..., description="User selected interests")

    # 🧠 Personality (RIASEC model)
    personality: Dict[str, float] = Field(
        ..., description="RIASEC personality scores (0 to 1)"
    )

    # 👥 External influences
    influence: Optional[List[str]] = Field(
        default=[], description="External influences like parents, friends"
    )

    # 🎓 Optional enhancements (for future scaling)
    education_level: Optional[str] = None
    preferred_category: Optional[str] = None

    class Config:
        schema_extra = {
            "example": {
                "interests": ["Software Development", "AI", "Problem Solving"],
                "personality": {
                    "R": 0.3,
                    "I": 0.9,
                    "A": 0.4,
                    "S": 0.2,
                    "E": 0.5,
                    "C": 0.3
                },
                "influence": ["parents", "social_media"],
                "education_level": "Undergraduate",
                "preferred_category": "Technology"
            }
        }
