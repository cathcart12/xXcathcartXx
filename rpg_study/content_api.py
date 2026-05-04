from __future__ import annotations

from .campaign_content import BOSS_BATTLE_PROMPTS, CAMPAIGN_DIALOGUE, SIDE_QUESTS


def get_campaign_scene(index: int) -> str:
    if not CAMPAIGN_DIALOGUE:
        return "No campaign dialogue loaded."
    return CAMPAIGN_DIALOGUE[index % len(CAMPAIGN_DIALOGUE)]


def get_side_quest(index: int) -> str:
    if not SIDE_QUESTS:
        return "No side quests loaded."
    return SIDE_QUESTS[index % len(SIDE_QUESTS)]


def get_boss_prompt(index: int) -> str:
    if not BOSS_BATTLE_PROMPTS:
        return "No boss prompts loaded."
    return BOSS_BATTLE_PROMPTS[index % len(BOSS_BATTLE_PROMPTS)]
