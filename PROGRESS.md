# Type Quest – Progress

Read this first on any PC. Update it at the end of every session, then commit and push.
The full plan for each step is in [PLAN.md](PLAN.md).

## Where we are

| | |
| --- | --- |
| **Current step** | 2.9 – Iteration 2 testing, screenshots and report section 3 |
| **Status** | Not started. All Iteration 2 code (2.1–2.8) done; their tests (2-T1 onwards), screenshots and notes deferred to 2.9 (student's choice) |
| **Next step** | 3.1 – `core/audio.py` |
| **Last updated** | 2026-12-19 |
| **Testing** | Manual only – see `docs/regression_checklist.md` |

**Status values:** Not started · Stubbed (files and empty methods made) · Coding · Testing · Done

## Session log

Newest first. One row per working session.

| Date | PC | Steps worked on | What happened / notes |
| --- | --- | --- | --- |
| 2026-12-19 | – | 2.8 | `Character`, `LoadingScreen` and placeholder `MainMenuScreen` done; added to `SCREENS`; login now goes to loading. Checked: alex and mrwheeler both go Login → Loading (about 1.5 s, knight runs from the left to the right of the bar) → Main Menu showing "Welcome, <first name>". Tip given: turn off Pylance auto-import completions (7 unwanted imports so far). |
| 2026-12-18 | – | 2.7 | Real login screen done: title, 2 boxes, Log In button, red/green message, Tab and Enter (Enter uses the button cooldown). All login cases checked. Text boxes redesigned (see Decisions and Failures): drawn in code with cut-off corners, pixel shadow and a gold border when focused. Tidy-up left: 2 unused auto-imports. |
| 2026-12-16 | – | 2.6 | `Button` and `TextInput` done, tried on the temporary login screen. Works: hover, left click once, fast double click counts once (cooldown), right click and drag-off ignored, typing capped at 20, Backspace, click outside unfocuses, typing ignored when unfocused, password shows `*`. Game runs with no errors. Several failures (see table). Widgets use `handleEvents` to match `Screen`. |
| 2026-12-16 | – | 2.5 | Demo data cut to 1 teacher + 2 students (see Decisions). `auth.py` and `seed.py` done after 3 review rounds. Checked: right/wrong password, NOCASE, spaces stripped, unknown user gives same message, empty fields, lockout after 3 then 'Try again in 30s', unlock after the time, `validatePassword` boundaries (7/8/20/21 chars, no letter, no number), alex and maya hashes differ and never contain the password. Seed runs once only. |
| 2026-12-15 | – | 2.1, 2.2, 2.3 | `PIXEL_SCALE` fixed to 4, so 2.1 done. 2.2: `screen.py`, `game.py`, `main.py` and temporary `screens/login.py` written; `game.py` took 5 review rounds (see Failures). 2.3: `error_log.py` and `assets.py` done after 5 review rounds; every Assets method checked (real/missing image, frames, missing frames, sound, missing sound, font, caching) and error_log.txt gets one line per missing file. 2.4: `database.py` done (seed moved to 2.5); every constraint checked (UNIQUE, CHECK, FK, NOCASE) and lockout columns update correctly; Game creates `data/typequest.db`. Evidence for Iteration 2 deferred to 2.9. |
| 2026-12-14 | – | 0.1, 0.2 | Folders, `.gitignore`, `requirements.txt`, venv made. Assets and content files copied (checked). Two 0.1 fixes found and fixed (see Failures). 0.1 done. 0.3 done: report sections 1–1.5 and 2 written (new document). 0.4 committed and pushed (b18d5cd). Tidy-up commits: `.gitkeep` added to `data/` and `evidence/`. Still to fix: old example .docx still tracked; `regression_checklist.md` is in the root, should be in `docs/`. Started 2.1. 2.1 committed (be50247) but `PIXEL_SCALE` must change 3 → 4 (backgrounds are 320 × 180). Old .docx no longer tracked. 2.2 spec given. |
| 2026-12-13 | – | Planning | PLAN.md and PROGRESS.md created |

## Step checklist

Tick a step only when its code works and its manual tests pass. Tick the "Report" line when that section is written up in Word.

### Step 0 – Setup
- [x] 0.1 Folders, `.gitignore`, `requirements.txt`, venv, `pip install pygame`
- [x] 0.2 Copy assets and `content.py` / `trivia_content.py`
- [x] 0.3 Report sections 1.1–1.5 and 2
- [x] 0.4 Commit: `Iteration 0 - project setup and assets`

### Iteration 2 – Structure, login, loading screen
- [x] 2.1 `config.py` (also: MAX_LOGIN_ATTEMPTS back to 3, add PIXEL_SCALE, remove screeninfo)
- [x] 2.2 `core/screen.py`, `core/game.py`, `main.py` (empty window opens)
- [x] 2.3 `core/error_log.py`, `core/assets.py`
- [x] 2.4 `database/database.py` (Schools, Classes, Users), `database/seed.py`
- [x] 2.5 `logic/auth.py` (checked by hand), `database/seed.py`
- [x] 2.6 `ui/button.py`, `ui/text_input.py`
- [x] 2.7 `screens/login.py`
- [x] 2.8 `sprites/character.py`, `screens/loading.py`, placeholder `screens/main_menu.py`
- [ ] 2.9 Manual tests 8–12 + screenshots
- [ ] Report section 3 · Commit

### Iteration 3 – Menus, settings, quit box, background, music
- [ ] 3.1 `core/audio.py`
- [ ] 3.2 `ui/widgets.py`, `ui/background.py`
- [ ] 3.3 `ui/slider.py`
- [ ] 3.4 Settings table, `getSettings` / `saveSettings`, `Game.loginUser` / `logout`
- [ ] 3.5 `screens/main_menu.py` (student + teacher)
- [ ] 3.6 `screens/settings.py`, `screens/quit_confirm.py`
- [ ] 3.7 Manual tests 1–7, 20–34 + regression checklist
- [ ] Report section 4 · Commit

### Iteration 4 – Choose your Quest and typing game
- [ ] 4.1 Subjects, Texts tables + seeding content
- [ ] 4.2 `logic/typing_engine.py`
- [ ] 4.3 Check typing engine rules by playing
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
- [ ] 5.5 Manual tests 53–62 + regression checklist
- [ ] Report section 6 · Commit

### Iteration 6 – Results, coins, leaderboards
- [ ] 6.1 GameSessions, WordProgress tables + database methods
- [ ] 6.2 `logic/progress.py`
- [ ] 6.3 `screens/results.py` saving, `screens/leaderboard.py`
- [ ] 6.4 Manual tests 40–44 + regression checklist
- [ ] Report section 7 · Commit

### Iteration 7 – Cosmetic shop
- [ ] 7.1 ShopItems, Inventory tables + seed items + database methods
- [ ] 7.2 `logic/cosmetics.py`, `logic/shop.py`
- [ ] 7.3 `ui/item_card.py`, `screens/shop.py`
- [ ] 7.4 Equipped items used in menu, game and background
- [ ] 7.5 Manual tests 35–39, 67 + regression checklist
- [ ] Report section 8 · Commit

### Iteration 8 – Teacher dashboard and accounts
- [ ] 8.1 TeacherActions table + database methods
- [ ] 8.2 `logic/teacher.py` (merge sort, TeacherService)
- [ ] 8.3 `ui/line_graph.py`
- [ ] 8.4 Teacher screens (dashboard, statistics, student detail, manage students)
- [ ] 8.5 Manual tests 13–17 + regression checklist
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
- [ ] 10.4 Game length manual tests + final regression
- [ ] Report section 11 · Commit

### Final write-up
- [ ] 11.1 Section 12 – validation table
- [ ] 11.2 Section 13 – running the program
- [ ] 11.3 Appendix A (final regression checklist) and Appendix B (source code)
- [ ] 11.4 Final video test (me testing every feature)

## Decisions and changes to the plan

Record anything we decide that differs from PLAN.md, so it is not forgotten on another PC.

| Date | Decision | Why |
| --- | --- | --- |
| 2026-12-16 | Seed only 1 school, 1 class (7A), 1 teacher (`mrwheeler` / `Teacher123`) and 2 students in 7A (`alex` and `maya`, both `Quest123`) – not the 9 demo students | Student's choice: less to write. Later tests that need more students (leaderboard ties in It6, sorting and empty class in It8, other-school checks) – add those students by hand in DB Browser or through Manage Students when that step comes, and say so in the report |
| 2026-12-18 | Text boxes drawn with `pygame.draw.rect` (cut-off corners, pixel shadow, gold border when focused) instead of stretching `text_box.png` | The 24 × 12 image stretched to 440 × 56 gave 55 px thick sides and a dark area smaller than the text. Rounded corners tried first; student wanted a more pixel-art look. Before/after screenshots for the report |
| 2026-12-13 | Passwords hashed with `hashlib` (salted SHA-256), not bcrypt | No extra install on school PCs |
| 2026-12-14 | Write a new Implementation document from scratch, not edit the example one | Student's choice; the example document is kept for reference only. Same section numbers (1–13, Appendix A/B) so PLAN.md still matches |
| 2026-12-14 | Python 3.11.9 in the venv | Version installed on this PC; report 1.2 says 3.11, not 3.8 |
| 2026-12-14 | Full screen on any device: fixed 1280 × 720 game scaled with `pygame.SCALED \| pygame.FULLSCREEN`, `FULLSCREEN` switch in config. `screeninfo` dropped | Works on any monitor with no extra library; layouts stay at fixed positions |
| 2026-12-14 | Final video is me testing every feature, not stakeholders playing | Student's choice. Stakeholder feedback still collected in each iteration's Review |
| 2026-12-14 | No automated unit tests: all testing manual (screenshots + explanation), regression by hand with `docs/regression_checklist.md`, final video test | Student found unittest too complex. Trade-off explained: regression by hand takes longer each iteration and some boundary tests need data set up by hand |
| 2026-12-15 | Evidence (tests, screenshots, notes) for all of Iteration 2 done together at 2.9, not after each step | Student's choice. Failures are logged in the table below so they are not lost |
| 2026-12-15 | Asset paths are relative to `assets/` (e.g. `login/Title.png`, `sounds/hit.wav`), so one method loads from any folder | Simpler than one method per folder |
| 2026-12-15 | `database/seed.py` written at the end of 2.5, not in 2.4 | Seeding needs `hashPassword` from `logic/auth.py`, which is made in 2.5 |
| 2026-12-15 | `Coins` column added to Users now (DEFAULT 0), not in Iteration 6 | Avoids changing the table later; the example schema has it from the start |
| 2026-12-13 | No login video background | Needs the extra `pygvideo` library |

## Failures and fixes (for the report)

Write these down as they happen. Each one goes into that iteration's "Failures and fixes" section.

| Iteration | What went wrong | Cause | Fix | Re-tested? |
| --- | --- | --- | --- | --- |
| 0 | Screens folder named `screen/` | Typo when creating folders | Rename to `screens/` (PLAN.md and imports use `screens`) | Yes |
| 0 | `import pygame` fails inside the venv | pygame installed globally (2.6.1), not in the venv | Activate venv, `pip install -r requirements.txt` | Yes – pygame 2.6.1 in venv |
| 2 | `game.py` and `screen.py` were empty (0 bytes) when run | Files not saved in VS Code | Ctrl+S / Save All, Auto Save turned on | Yes |
| 2 | `AttributeError` on `handle_events` | Method renamed to `handleEvents` but old name still called | Same camelCase name everywhere | Yes |
| 2 | Game ran at the wrong speed / `dt` far too big | `clock.tick()` called twice a frame, result in milliseconds | One `tick(FPS)` at the top of the loop, divided by 1000 for seconds | Yes |
| 2 | `TypeError` when changing screen | Called the whole `screenClasses` dictionary instead of one class | `self.screenClasses[name](self)` | Yes |
| 2 | Esc did nothing while a screen was showing | Esc check came after the screen `elif`, so never reached | Esc check moved before the overlay / screen checks | Yes |
| 2 | Esc would crash with `pygame.error: display Surface quit` | `quit()` called `pygame.quit()` mid-frame, then `draw()` used the closed window | `quit()` only sets `running = False`; `pygame.quit()` runs once after the loop | Yes – game opens to the login screen |
| 2 | `AttributeError: module 'datetime' has no attribute 'now'` | `import datetime` imports the module; `now()` is on the `datetime` class inside it | `from datetime import datetime` | Yes |
| 2 | `ImportError: cannot import name 'Assets' from 'assets'` | Import missing the folder name; the game runs from the project folder | `from core.assets import Assets` | Yes |
| 2 | Images loaded from the wrong folder | Path not joined to the assets folder | `os.path.join(ASSETS_DIR, path)` | Yes |
| 2 | Same image returned at the wrong size | Image cache keyed by path only | Key is `(path, scale)` | Yes |
| 2 | `getFrames` and `getImage` overwrote each other in the cache | Both stored under the same key (one a Surface, one a list) | `getFrames` gets the sheet through `getImage` and does not cache the list | Yes |
| 2 | Missing file would crash the game | No try/except round loading; missing sound raises `FileNotFoundError`, not `pygame.error` | Catch `(pygame.error, FileNotFoundError)`, log it, use a placeholder or `None` | Yes – missing image gives placeholder, missing sound gives `None`, both logged |
| 2 | Nothing written to `error_log.txt`; then `TypeError` / `AttributeError` | A local `logError` method that only printed (no `self`), then old `self.logError` calls left after it was deleted | Deleted the method, call the imported `logError("Missing image: " + path)` | Yes |
| 2 | `ImportError: cannot import name 'PLACEHOLDER_SIZE' from 'config'` | Constants used in `assets.py` but never added to config | Added `PLACEHOLDER_SIZE` and `FONT_NAME` to config.py | Yes |
| 2 | `database/database.py` not found | File saved as `databasy.py` (typo) | Renamed the file and fixed the import in `game.py` | Yes – game creates `data/typequest.db` |
| 2 | Seed file named `test.py` | Naming slip | Renamed to `database/seed.py`, import in `game.py` fixed | Yes |
| 2 | Students seeded with no class (ClassID NULL) | `classId` not passed to `addUser` | Pass `classId` as 6th argument | Yes – both in 7A |
| 2 | `TypeError: '>' not supported between 'NoneType' and 'float'` on every login | `LockedUntil` is NULL for users never locked | `if user["LockedUntil"] is not None and ...` | Yes |
| 2 | `IndexError: No item with that key` on login | Used column names `Password` and `ID`; table has `PasswordHash` and `UserID` | Correct column names | Yes |
| 2 | Lockout after 5 tries instead of 3 | `MAX_LOGIN_ATTEMPTS = 5` redefined in `auth.py`, different from config | Deleted local constants, import from config; lengths and messages built from config too | Yes – locks on the 3rd try |
| 2 | `TypeError: getFont() takes 2 positional arguments but 3 were given` – game closed straight away | Temporary `login.py` still called `getFont(None, 36)` from before `getFont` was changed to take only a size | `getFont(36)` | Yes – game opens to the login screen |
| 2 | `NameError: TextInput` is not defined in `login.py` | Class used without importing it | `from ui.text_input import TextInput` | Yes |
| 2 | `ModuleNotFoundError: No module named '_curses'` | VS Code auto-import added `from curses import COLORS` to `button.py` | `from config import COLORS, ...` | Yes |
| 2 | Button font size 24 instead of 32 | Constants redefined in `button.py` / `text_input.py` with different values from config | Deleted local constants, import from config | Yes |
| 2 | Button images would be pink placeholders | Paths started with `assets/`, but `getImage` already adds the assets folder | Paths start at `images/...` | Yes – no new lines in error log |
| 2 | `ImportError: cannot import name 'TextInput'` | Class named `TextBox` | Renamed to `TextInput` | Yes |
| 2 | Cursor drawn after the placeholder word in an empty box | Used the placeholder's rect for the cursor position | Cursor at `rect.x + INPUT_PADDING` when text is empty | Yes |
| 2 | `TypeError: missing 'onClick'` | Button created with 4 arguments | Pass `self.sayHello` as 5th | Yes |
| 2 | `AttributeError: 'Button' object has no attribute 'update'`; button did not react | `testButton.update(dt)` called, but `testButton.handleEvents(event)` missing | Button only in `handleEvents` and `draw` | Yes |
| 2 | `TypeError: missing 'placeholder' and 'maxLength'` | When the box numbers were swapped for constants, the arguments after the rectangle were deleted too | Put the placeholder, max length and `True` back after the rectangle | Yes |
| 2 | Text sat on the box border and spilled over it | Tiny `text_box.png` stretched unevenly (18× wide, 4.7× high) | Boxes drawn in code (see Decisions) | Yes – before/after screenshots |
| 2 | `KeyError: 'INPUT_FILL'` | New colours used but not added to the `COLORS` dictionary | Added `INPUT_FILL`, `INPUT_BORDER`, `INPUT_SHADOW` to `COLORS` | Yes |
| 2 | Cursor blinked in the box not being typed in, and never in the focused one | Wrong indentation: `else` belonged to the outer `if`, and `draw.line` was inside the `else` | Nested `if` inside the focused check, `draw.line` lined up with the inner `if` | Yes |
| 2 | Box still rounded with no fill, so the shadow showed as an outline | `drawFrame` was still one rounded outline | `drawFrame` draws a fill plus 4 border strips that stop short of the corners | Yes |
| 2 | `KeyError` for `BAR_BACKGROUND` / `BAR_FILL` | Colours used but not in `COLORS` | Reused `INPUT_FILL` and `INPUT_BORDER` | Yes |
| 2 | `AttributeError: 'Game' object has no attribute 'font'`, then `TypeError` in `getFont` | Fonts come from Assets; old 2-argument `getFont(path, size)` call used again | `self.game.assets.getFont(SIZE)` | Yes |
| 2 | Unwanted imports (`numpy`, `email.mime`, `pygame.font`, `core.game`) | VS Code auto-import completions | Deleted; setting turned off | Yes |
| 2 | `NameError: WELCOME_FONT_SIZE` | Constant used but not defined | Added at the top of `main_menu.py` | Yes |
| 2 | `AttributeError: 'LoginScreen' object has no attribute 'titleImage'` | Deleting the unused `from core import game` import also deleted the line that loads the title (it uses the `game` parameter) | Line put back in `__init__` | Yes |
| 2 | `TypeError: argument 1 must be Surface, not Rect` | `blit` given only the rect | `blit(image, rect)` | Yes – "Welcome, Alex" shown |
