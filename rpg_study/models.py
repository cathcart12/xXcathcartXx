from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class Question:
    id: str
    topic: str
    prompt: str
    choices: List[str]
    answer_index: int
    explanation: str
    difficulty: int = 1


@dataclass
class PlayerProfile:
    username: str
    xp: int = 0
    level: int = 1
    streak: int = 0
    battles_won: int = 0
    quizzes_taken: int = 0
    weak_topics: dict[str, int] = field(default_factory=dict)
    achievements: List[str] = field(default_factory=list)
    last_played: str = ""

    def add_xp(self, amount: int) -> None:
        self.xp += amount
        while self.xp >= self.level * 100:
            self.level += 1

    def record_topic_result(self, topic: str, correct: bool) -> None:
        if correct:
            self.weak_topics[topic] = max(0, self.weak_topics.get(topic, 0) - 1)
        else:
            self.weak_topics[topic] = self.weak_topics.get(topic, 0) + 1

    def touch(self) -> None:
        self.last_played = datetime.utcnow().isoformat()


@dataclass
class BattleResult:
    score: int
    total: int
    passed: bool
    xp_gained: int
    reward: str
