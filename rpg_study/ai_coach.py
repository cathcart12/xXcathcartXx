from __future__ import annotations

from .models import PlayerProfile


def coach_intro(profile: PlayerProfile) -> str:
    return (
        f"Welcome back, {profile.username}. "
        f"You are level {profile.level} with {profile.xp} XP. "
        "Let's target your weak topics and keep the streak alive."
    )


def adaptive_guidance(score: int, total: int, weak_topics: dict[str, int]) -> str:
    ratio = score / total if total else 0
    weak_sorted = sorted(weak_topics.items(), key=lambda x: x[1], reverse=True)
    top_weak = ", ".join(topic for topic, misses in weak_sorted[:3] if misses > 0)

    if ratio >= 0.9:
        base = "Elite performance. You're ready for tougher scenario-based prompts."
    elif ratio >= 0.8:
        base = "Great momentum. Sharpen speed and precision with mixed-difficulty drills."
    elif ratio >= 0.6:
        base = "Solid foundation. Revisit key concepts and repeat with spaced practice."
    else:
        base = "Build fundamentals first, then retake short focused quizzes daily."

    if top_weak:
        return f"{base} Focus next on: {top_weak}."
    return base
