from __future__ import annotations

import random

from .ai_coach import adaptive_guidance, coach_intro
from .content_api import get_boss_prompt, get_campaign_scene, get_side_quest
from .models import BattleResult, PlayerProfile, Question
from .question_bank import QUESTION_BANK
from .storage import load_profile, save_profile


class StudyEngine:
    def __init__(self, username: str) -> None:
        self.profile = load_profile(username)

    def _pick_questions(self, count: int = 5) -> list[Question]:
        weak = sorted(self.profile.weak_topics.items(), key=lambda x: x[1], reverse=True)
        prioritized_topics = [t for t, misses in weak if misses > 0][:2]

        prioritized = [q for q in QUESTION_BANK if q.topic in prioritized_topics]
        pool = QUESTION_BANK[:]
        random.shuffle(pool)

        chosen: list[Question] = []
        for q in prioritized:
            if len(chosen) < count:
                chosen.append(q)

        for q in pool:
            if len(chosen) >= count:
                break
            if q not in chosen:
                chosen.append(q)

        return chosen[:count]

    def play_quiz_battle(self, count: int = 5) -> BattleResult:
        questions = self._pick_questions(count)
        score = 0

        print("\n🧠 AI Coach:", coach_intro(self.profile))
        print("⚔️ Battle Start: Defeat the Quiz Beast with correct answers!")
        print("📜 Story:", get_campaign_scene(self.profile.quizzes_taken))
        print("🧩 Side Quest:", get_side_quest(self.profile.quizzes_taken))

        for idx, q in enumerate(questions, start=1):
            print(f"\n[{idx}/{count}] {q.topic} | Difficulty {q.difficulty}")
            print(q.prompt)
            for i, choice in enumerate(q.choices, start=1):
                print(f"  {i}. {choice}")

            answer = self._read_answer(len(q.choices))
            correct = (answer - 1) == q.answer_index
            self.profile.record_topic_result(q.topic, correct)

            if correct:
                score += 1
                print("✅ Critical hit!", q.explanation)
            else:
                print(f"❌ Missed. Correct: {q.choices[q.answer_index]}")
                print("   Tip:", q.explanation)

        self.profile.quizzes_taken += 1
        passed = score >= int(count * 0.8)
        reward = self._resolve_rewards(score, count, passed)
        xp_gained = self._xp_from_score(score, count)
        self.profile.add_xp(xp_gained)
        self.profile.touch()
        save_profile(self.profile)

        print("\n📊 Battle Report")
        print(f"Score: {score}/{count}")
        print(f"XP Gained: {xp_gained}")
        print("AI Coach:", adaptive_guidance(score, count, self.profile.weak_topics))
        if passed:
            print("👹 Boss Teaser:", get_boss_prompt(self.profile.battles_won))

        if reward:
            print(f"🎁 Reward: {reward}")

        return BattleResult(score, count, passed, xp_gained, reward)

    def _xp_from_score(self, score: int, total: int) -> int:
        base = 20 * score
        bonus = 30 if score == total else 10 if score >= int(total * 0.8) else 0
        return base + bonus

    def _resolve_rewards(self, score: int, total: int, passed: bool) -> str:
        if passed:
            self.profile.battles_won += 1
            self.profile.streak += 1
            rewards = [
                "Bronze Circuit Badge",
                "+1 Skill Point",
                "Loot Chest: Cable Mastery",
                "Potion of Focus",
                "CompTIA Apprentice Token",
            ]
            reward = random.choice(rewards)
            if self.profile.streak == 3 and "3-Day Streak" not in self.profile.achievements:
                self.profile.achievements.append("3-Day Streak")
            return reward

        self.profile.streak = 0
        return ""

    def print_profile(self) -> None:
        p = self.profile
        print("\n👤 Player Profile")
        print(f"Name: {p.username}")
        print(f"Level: {p.level} | XP: {p.xp} | Streak: {p.streak}")
        print(f"Battles Won: {p.battles_won}/{p.quizzes_taken}")
        if p.achievements:
            print("Achievements:", ", ".join(p.achievements))
        weak = sorted(p.weak_topics.items(), key=lambda x: x[1], reverse=True)[:5]
        if weak:
            print("Weak Topics:", ", ".join(f"{t}({m})" for t, m in weak if m > 0) or "None")

    @staticmethod
    def _read_answer(max_choice: int) -> int:
        while True:
            raw = input(f"Answer (1-{max_choice}): ").strip()
            if raw.isdigit() and 1 <= int(raw) <= max_choice:
                return int(raw)
            print("Enter a valid number.")
