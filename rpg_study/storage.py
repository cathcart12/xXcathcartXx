from __future__ import annotations

import json
from pathlib import Path

from .models import PlayerProfile


PROFILE_PATH = Path("player_profile.json")


def load_profile(username: str) -> PlayerProfile:
    if not PROFILE_PATH.exists():
        profile = PlayerProfile(username=username)
        save_profile(profile)
        return profile

    data = json.loads(PROFILE_PATH.read_text())
    if data.get("username") != username:
        data["username"] = username

    return PlayerProfile(**data)


def save_profile(profile: PlayerProfile) -> None:
    PROFILE_PATH.write_text(
        json.dumps(
            {
                "username": profile.username,
                "xp": profile.xp,
                "level": profile.level,
                "streak": profile.streak,
                "battles_won": profile.battles_won,
                "quizzes_taken": profile.quizzes_taken,
                "weak_topics": profile.weak_topics,
                "achievements": profile.achievements,
                "last_played": profile.last_played,
            },
            indent=2,
        )
    )
