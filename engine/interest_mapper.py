
# 🔗 Maps user interests → system skills

INTEREST_TO_SKILLS = {

    # 💻 TECHNOLOGY
    "Software Development": ["programming", "problem solving"],
    "Web Development": ["frontend", "backend", "api"],
    "Mobile App Development": ["mobile dev", "programming"],
    "Game Development": ["programming", "graphics"],
    "Artificial Intelligence": ["machine learning", "python"],
    "Machine Learning": ["machine learning", "algorithms"],
    "Data Science": ["python", "statistics", "data analysis"],
    "Cybersecurity": ["security", "networking"],
    "Cloud Computing": ["cloud", "devops"],
    "DevOps": ["docker", "ci/cd", "cloud"],
    "Blockchain": ["blockchain", "cryptography"],

    # 📊 DATA & ANALYTICS
    "Data Analysis": ["data analysis", "excel", "sql"],
    "Business Analytics": ["analysis", "strategy"],
    "Statistics": ["statistics", "math"],
    "Research": ["research", "analysis"],

    # 🎨 DESIGN & CREATIVE
    "Graphic Design": ["design", "creativity"],
    "UI Design": ["design", "ui"],
    "UX Design": ["design", "research"],
    "Video Editing": ["editing", "storytelling"],
    "Animation": ["graphics", "creativity"],
    "Photography": ["visual sense", "creativity"],

    # ✍️ CONTENT & MEDIA
    "Content Creation": ["creativity", "communication"],
    "Writing": ["writing", "research"],
    "Blogging": ["writing", "communication"],
    "Copywriting": ["writing", "marketing"],
    "Social Media Management": ["communication", "strategy"],

    # 🎵 ARTS
    "Music": ["music", "creativity"],
    "Singing": ["music", "voice"],
    "Acting": ["expression", "confidence"],
    "Dance": ["fitness", "expression"],

    # 💼 BUSINESS & MANAGEMENT
    "Entrepreneurship": ["business", "leadership"],
    "Startups": ["business", "strategy"],
    "Marketing": ["marketing", "strategy"],
    "Digital Marketing": ["marketing", "seo"],
    "Sales": ["communication", "persuasion"],
    "Finance": ["analysis", "math"],
    "Investing": ["finance", "analysis"],
    "Product Management": ["strategy", "communication"],

    # 🧠 SOCIAL & HUMAN
    "Psychology": ["analysis", "empathy"],
    "Counseling": ["empathy", "communication"],
    "Teaching": ["communication", "patience"],
    "Public Speaking": ["confidence", "communication"],
    "Leadership": ["leadership", "decision making"],

    # 🏃 HEALTH & FITNESS
    "Fitness": ["fitness", "discipline"],
    "Gym Training": ["fitness", "strength"],
    "Sports": ["fitness", "teamwork"],
    "Yoga": ["discipline", "focus"],

    # 🔧 PRACTICAL / HANDS-ON
    "Mechanical Work": ["mechanics"],
    "Electrical Work": ["electronics"],
    "DIY Projects": ["problem solving", "creativity"],
    "Cooking": ["creativity", "execution"],
    "Car Repair": ["mechanics", "problem solving"],

    # 🌍 GENERAL / LIFE SKILLS
    "Travel": ["adaptability"],
    "Networking": ["communication"],
    "Time Management": ["discipline"],
    "Problem Solving": ["problem solving"],
    "Critical Thinking": ["analysis"]
}


def map_interests_to_skills(interests):
    """
    Converts user-selected interests into system-recognized skills
    """

    skills = set()

    for interest in interests:
        mapped = INTEREST_TO_SKILLS.get(interest, [])
        skills.update(mapped)

    return list(skills)
