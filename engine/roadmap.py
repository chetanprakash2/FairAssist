
from data import CAREERS


def get_roadmap(career):
    """
    Returns structured roadmap with phases
    """

    base_steps = CAREERS[career].get("roadmap", [])

    # 🧠 convert simple steps → structured phases
    roadmap = []

    for i, step in enumerate(base_steps):

        if i == 0:
            phase = "Beginner"
            duration = "1-2 months"
        elif i == 1:
            phase = "Intermediate"
            duration = "2-4 months"
        elif i == 2:
            phase = "Advanced"
            duration = "3-6 months"
        else:
            phase = "Expert"
            duration = "Ongoing"

        roadmap.append({
            "phase": phase,
            "step": step,
            "estimated_time": duration
        })

    return roadmap
