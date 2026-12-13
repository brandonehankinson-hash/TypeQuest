# Type Quest – Progress

Read this first on any PC. Update it at the end of every session, then commit and push.
The full plan for each step is in [PLAN.md](PLAN.md).

## Where we are

| | |
| --- | --- |
| **Current step** | 0.1 – Create folders, `.gitignore`, `requirements.txt`, virtual environment |
| **Status** | Not started |
| **Next step** | 0.2 – Copy assets and content files |
| **Last updated** | 2026-12-13 |
| **Unit tests passing** | 0 of 0 |

**Status values:** Not started · Stubbed (files and empty methods made) · Coding · Testing · Done

## Session log

Newest first. One row per working session.

| Date | PC | Steps worked on | What happened / notes |
| --- | --- | --- | --- |
| 2026-12-13 | – | Planning | PLAN.md and PROGRESS.md created |

## Step checklist

Tick a step only when its code works and its tests pass. Tick the "Report" line when that section is written up in Word.

### Step 0 – Setup
- [ ] 0.1 Folders, `.gitignore`, `requirements.txt`, venv, `pip install pygame`
- [ ] 0.2 Copy assets and `content.py` / `trivia_content.py`
- [ ] 0.3 Report sections 1.1–1.5 and 2
- [ ] 0.4 Commit: `Iteration 0 - project setup and assets`

### Iteration 2 – Structure, login, loading screen
- [ ] 2.1 `config.py`
- [ ] 2.2 `core/screen.py`, `core/game.py`, `main.py` (empty window opens)
- [ ] 2.3 `core/error_log.py`, `core/assets.py`
- [ ] 2.4 `database/database.py` (Schools, Classes, Users), `database/seed.py`
- [ ] 2.5 `logic/auth.py` + `tests/test_auth.py`
- [ ] 2.6 `ui/button.py`, `ui/text_input.py`
- [ ] 2.7 `screens/login.py`
- [ ] 2.8 `sprites/character.py`, `screens/loading.py`, placeholder `screens/main_menu.py`
- [ ] 2.9 Manual tests 8–12 + screenshots
- [ ] Report section 3 · Commit

### Iteration 3 – Menus, settings, quit box, background, music
- [ ] 3.1 `core/audio.py`
- [ ] 3.2 `ui/widgets.py`, `ui/background.py`
- [ ] 3.3 `ui/slider.py`
- [ ] 3.4 Settings table, `getSettings` / `saveSettings`, `Game.loginUser` / `logout`
- [ ] 3.5 `screens/main_menu.py` (student + teacher)
- [ ] 3.6 `screens/settings.py`, `screens/quit_confirm.py`
- [ ] 3.7 `tests/test_settings.py` + manual tests 1–7, 20–34
- [ ] Report section 4 · Commit

### Iteration 4 – Choose your Quest and typing game
- [ ] 4.1 Subjects, Texts tables + seeding content
- [ ] 4.2 `logic/typing_engine.py`
- [ ] 4.3 `tests/test_typing_engine.py`, `tests/test_database.py`
- [ ] 4.4 `screens/mode_select.py`
- [ ] 4.5 `sprites/enemy.py`, `screens/typing_game.py`
- [ ] 4.6 `screens/pause.py`, `screens/results.py`
- [ ] 4.7 Manual tests 45–50
- [ ] Report section 5 · Commit

### Iteration 5 – Trivia penalty
- [ ] 5.1 TriviaQuestions table + seeding
- [ ] 5.2 `logic/trivia.py`
- [ ] 5.3 `restoreLives()` / `addPoints()` in TypingEngine
- [ ] 5.4 `screens/trivia.py` overlay, hooked into the typing game
- [ ] 5.5 `tests/test_trivia.py` + manual tests 53–62
- [ ] Report section 6 · Commit

### Iteration 6 – Results, coins, leaderboards
- [ ] 6.1 GameSessions, WordProgress tables + database methods
- [ ] 6.2 `logic/progress.py`
- [ ] 6.3 `screens/results.py` saving, `screens/leaderboard.py`
- [ ] 6.4 `tests/test_progress.py` + manual tests 40–44
- [ ] Report section 7 · Commit

### Iteration 7 – Cosmetic shop
- [ ] 7.1 ShopItems, Inventory tables + seed items + database methods
- [ ] 7.2 `logic/cosmetics.py`, `logic/shop.py`
- [ ] 7.3 `ui/item_card.py`, `screens/shop.py`
- [ ] 7.4 Equipped items used in menu, game and background
- [ ] 7.5 `tests/test_shop.py` + manual tests 35–39, 67
- [ ] Report section 8 · Commit

### Iteration 8 – Teacher dashboard and accounts
- [ ] 8.1 TeacherActions table + database methods
- [ ] 8.2 `logic/teacher.py` (merge sort, TeacherService)
- [ ] 8.3 `ui/line_graph.py`
- [ ] 8.4 Teacher screens (dashboard, statistics, student detail, manage students)
- [ ] 8.5 `tests/test_teacher.py` + manual tests 13–17
- [ ] Report section 9 · Commit

### Iteration 9 – Robustness and polish
- [ ] 9.1 Error catching in `Game.run()` + `screens/error_screen.py`
- [ ] 9.2 Damaged database recovery
- [ ] 9.3 Missing asset checks
- [ ] 9.4 (Optional) `ui/particles.py`
- [ ] 9.5 Manual tests R1–R8 + full regression
- [ ] Report section 10 · Commit

### Changes after Iteration 9
- [ ] 10.1 Improvements from using the game (report 11.1)
- [ ] 10.2 Game length (1 / 5 / 10 min)
- [ ] 10.3 New shop items, rarity, shop pages
- [ ] 10.4 `tests/test_game_length.py` + final regression
- [ ] Report section 11 · Commit

### Final write-up
- [ ] 11.1 Section 12 – validation table
- [ ] 11.2 Section 13 – running the program and tests
- [ ] 11.3 Appendix A (test output) and Appendix B (source code)
- [ ] 11.4 Final QA user testing videos

## Decisions and changes to the plan

Record anything we decide that differs from PLAN.md, so it is not forgotten on another PC.

| Date | Decision | Why |
| --- | --- | --- |
| 2026-12-13 | Passwords hashed with `hashlib` (salted SHA-256), not bcrypt | No extra install on school PCs |
| 2026-12-13 | No login video background | Needs the extra `pygvideo` library |

## Failures and fixes (for the report)

Write these down as they happen. Each one goes into that iteration's "Failures and fixes" section.

| Iteration | What went wrong | Cause | Fix | Re-tested? |
| --- | --- | --- | --- | --- |
| | | | | |
