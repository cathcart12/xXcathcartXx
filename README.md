# xXcathcartXx

A larger, modular **RPG-style A+ Core 1 study app** with progression, profile persistence, and adaptive quiz behavior.

## Features
- 300-question bank distributed across Core 1 domains.
- RPG battle loop with pass/fail, XP, streaks, and rewards.
- Persistent player profile in `player_profile.json`.
- Adaptive topic targeting based on weak-topic history.
- AI-coach style guidance summaries after each run.
- Massive campaign content pack with thousands of dialogue lines and side quests.

## Run locally
```bash
python3 app.py
```

## Project structure
- `app.py` - entry point + menu loop.
- `rpg_study/models.py` - data models for questions and profile.
- `rpg_study/question_bank.py` - large Core 1 practice bank.
- `rpg_study/engine.py` - quiz battle engine, reward + XP logic.
- `rpg_study/ai_coach.py` - feedback generation.
- `rpg_study/storage.py` - JSON profile persistence.

## Next steps
- Plug in real LLM API-generated questions (OpenAI) based on weak objectives.
- Add objective-by-objective Core 1 blueprint mapping.
- Add boss battles, inventory, and skill-tree unlocks.
