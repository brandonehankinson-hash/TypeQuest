# Type Quest – Build & Report Plan

13 December 2026 · Live version: https://claude.ai/artifact/HgCY9yVvNXT1WS7Nq31i6B

Progress is tracked in [PROGRESS.md](PROGRESS.md): which step we're on, a session log, decisions, and failures and fixes.

## Purpose and ground rules

We will rebuild Type Quest from scratch in 9 iterations. The finished game will match the example in `NEA PROJECT/TypeQuest`, but the code will be simple enough to explain line by line in the write-up. Each step names the files to create, the classes and functions to stub out, the tests to write and the evidence to paste into the Word report.

**How we work, prompt by prompt**

1. I describe the next step: which files to create, what each class and function does, its parameters and what it returns.
2. You create the stubs (`pass` bodies plus a docstring).
3. You fill them in yourself, or ask me for the code of one named function at a time.
4. You run the game, carry out the manual tests and the regression checklist, take screenshots, and fill in that iteration's report section.
5. Commit to Git with a message such as `Iteration 3 - main menu and settings`.

**Code rules (A level)**

- **Simple classes only.** One parent class, `Screen`, that every screen inherits from. That covers inheritance and polymorphism for the mark scheme. No abstract base classes, decorators, `@property`, `**kwargs` plumbing, metaclasses or mixins.
- **Limited dependency injection.** The `Game` object is passed into every screen (`Screen(game)`). Logic classes are given the `Database` object in their constructor, so no logic class opens its own connection. That is the only injection we use.
- **Simple SQL.** One `Database` class with one method per query, `?` placeholders and a `commit()` after each write. No transactions, no `with connection:` blocks, no UPSERT, no schema migrations. Keep the CHECK, UNIQUE and FOREIGN KEY constraints, because they are easy to explain and they earn marks.
- **One screen at a time, plus one overlay.** No scene stack. `Game` holds `currentScreen` and an optional `overlay` (pause, quit box, trivia).
- **Naming** as in the Design: camelCase for variables and methods, PascalCase for classes, UPPER_CASE for constants in `config.py`.
- **Never crash on a missing file.** Use `try/except`, show a placeholder image and write a line to `error_log.txt`.

**Testing rules**

- **No automated unit tests** (decided 2026-12-14, see PROGRESS.md). Everything is tested by hand: no `unittest`, no GUI automation, no test driver.
- Every feature is tested against the Design test plan (tests 1–67). Every test gets a screenshot and a written explanation, and at the end I record a video of myself testing every feature.
- Regression is done by hand with a short regression checklist (see Testing approach).

**Not brought across from the example:** the `tools/` folder (asset and sound generators, GUI test driver, scenarios, video setup), the `poc/` folder, `data/scenario_test.db`, and the old database files. The new game builds its own database on first run.

## Features the finished game must have

The new game has to do everything below. That covers success criteria SC1–SC5 and SC7–SC10. SC6 (multiplayer) stays out of scope, as in the example report.

| Area | What the player or teacher sees | SC |
| --- | --- | --- |
| Login | Username and password, the same message for any failed login, 30 s lockout after 3 failures, double-click protection | SC1, SC2 |
| Loading screen | The knight runs across a progress bar while assets load | SC3 |
| Main menu | Student version (Play, Leaderboard, Shop, Settings, Quit) and teacher version (Dashboard, Settings, Quit). Coins and character panel. | SC3 |
| Settings | Music and sound-effect sliders (0–1), saved for each user | – |
| Quit box | Overlay with Yes / No | – |
| Choose your Quest | 6 subjects × 3 difficulties × 3 game lengths (1, 5 or 10 min) | SC5 |
| Typing game | Countdown, 3 lives, points per correct key, clean-word bonus × difficulty, timer, enemy health bar = progress, pause overlay | SC7 |
| Trivia penalty | After 3 mistakes, one multiple-choice question. Right = lives back; wrong = −10 points, correct answer shown, lives back | SC8 |
| Results | Score, WPM, accuracy, coins earned, personal best, new words | SC9 |
| Leaderboard | Class and School tabs, a tab for each game length, ties ranked 1, 2, 2, 4, podium | SC4 |
| Shop | Characters, themes, spell effects. Buy and equip, 6 items per page, Epic (300+) and Legendary (1000+) tiers | SC9 |
| Teacher dashboard | Class summary and recent account changes | SC10 |
| Statistics | Class table sorted by any column (merge sort) | SC10 |
| Student detail | WPM line graph and tricky words | SC10 |
| Manage students | Add, reset password and remove (with confirmation). Every change is logged. | SC10 |
| Robustness | Missing image → placeholder; missing sound → silent; damaged save → new one; unexpected error → error screen and log | – |

Demo logins created on first run: teacher `mrwheeler` / `Teacher123`, student `alex` / `Quest123`.

## Assets and content to copy across

Copy these into the new project exactly as they are, in Step 0. Keep the folder names, because the asset paths in the plan rely on them.

| Copy from `NEA PROJECT/TypeQuest/` | To `Type_Quest/` | Contents |
| --- | --- | --- |
| `assets/images/backgrounds/` | same | 6 themes (castle, forest, volcano, frozen, cavern, cosmic), each `layer0.png`–`layer3.png` |
| `assets/images/characters/` | same | 9 character sprite sheets, 28 × 28 frames (idle 0–1, run 2–5, attack 6–8, hurt 9) |
| `assets/images/enemies/` | same | 6 slime sheets, 24 × 20 frames (idle 0–3, hit 4, defeated 5) |
| `assets/images/icons/` | same | 12 icons (coin, hearts, lock, trophy, tick, cross…) |
| `assets/images/ui/` | same | buttons (4 states), answer buttons (4 colours × 4 states), panel, parchment, podiums, text boxes, `title.png` |
| `assets/login/` | same | login text boxes, icons, `Title.png`, click / hover / error sounds |
| `assets/sounds/` | same | 12 sound effects (.wav) |
| `assets/music/` | same | `menu_theme.wav`, `battle_theme.wav` |
| `database/content.py` | `database/content.py` | 36 typing passages (data only) |
| `database/trivia_content.py` | `database/trivia_content.py` | 30 trivia questions (data only) |

The 6 MB `assets/video/Login_Background_Loop.mp4` is optional. Playing it needs an extra library (`pygvideo`), so the plan uses the castle parallax background on the login screen instead.

**Do not copy:** `tools/` (asset and sound generators, GUI driver, scenarios, video setup), `poc/`, `Spec/`, `data/*.db`, `data/error_log.txt`, `docs/screenshots/`, any `__pycache__`, and every `.py` file other than the two content files.

The shop items list (names, prices, asset keys) is small. You will type it into `database/seed.py` yourself in Iteration 7, and I will give you the exact list then.

## Program structure

The finished project has 6 code folders, each with one job. Screens only draw and handle input. Logic classes hold the rules and never draw anything. `Database` is the only class that runs SQL. Files marked (It N) are first created in that iteration.

```
Type_Quest/
  main.py                 starts the game on the login screen (It 2)
  config.py               every constant: sizes, colours, paths, limits (It 2)
  requirements.txt        pygame (It 0)
  core/
    game.py               Game: window, clock, main loop, current screen + overlay (It 2)
    screen.py             Screen: parent class of every screen (It 2)
    assets.py             Assets: loads and caches images, fonts, sounds (It 2)
    audio.py              Audio: sound effects, music, volume (It 3)
    error_log.py          logError() writes to data/error_log.txt (It 2)
  database/
    database.py           Database: one method per SQL query (It 2, grows every iteration)
    seed.py               demo school, classes, users, shop items (It 2, grows)
    content.py            copied: typing passages
    trivia_content.py     copied: trivia questions
  logic/
    auth.py               validation, hashing, AuthService.login (It 2)
    typing_engine.py      TypingEngine: all typing-game rules (It 4)
    trivia.py             Trivia class + chooseQuestion() (It 5)
    progress.py           coins, personal best, ranking (It 6)
    cosmetics.py          defaults and safe lookups for equipped items (It 7)
    shop.py               Shop: buy and equip (It 7)
    teacher.py            merge sort + TeacherService (It 8)
  ui/
    button.py             Button (It 2)
    text_input.py         TextInput (It 2)
    widgets.py            drawText, drawPanel, dimScreen, drawCoins (It 3)
    background.py         ParallaxBackground (It 3)
    slider.py             Slider (It 3)
    item_card.py          ItemCard(Button): inheritance (It 7)
    line_graph.py         drawLineGraph() (It 8)
    particles.py          simple spell sparks (It 9, optional)
  sprites/
    character.py          Character: animated player (It 2)
    enemy.py              Enemy: slime + health bar (It 4)
  screens/
    login.py  loading.py  main_menu.py                (It 2-3)
    settings.py  quit_confirm.py                      (It 3)
    mode_select.py  typing_game.py  pause.py  results.py  (It 4)
    trivia.py                                         (It 5)
    leaderboard.py                                    (It 6)
    shop.py                                           (It 7)
    teacher_dashboard.py  statistics.py  student_detail.py  manage_students.py  (It 8)
    error_screen.py                                   (It 9)
  docs/
    regression_checklist.md   one line per finished feature, re-checked by hand before each commit
  assets/                 copied (see above)
  data/                   typequest.db and error_log.txt are created at run time (git-ignored)
  evidence/               screenshots and videos for the report, one folder per iteration
```

**How screens change.** `Game` keeps one `currentScreen` and at most one `overlay`. `game.changeScreen("mainMenu")` looks the name up in a dictionary of screen classes and creates a new one. `game.openOverlay(...)` / `game.closeOverlay()` handle the pause box, quit box and trivia. While an overlay is open it receives the input, and both are drawn. This replaces the example's scene stack and `**kwargs`. Any extra information a screen needs (for example the results stats) is stored on `game`, such as `game.lastResults`.

**The inheritance used (enough for the mark scheme):** every screen inherits from `Screen`, and `ItemCard` inherits from `Button`. Polymorphism: the main loop calls `handleEvent`, `update` and `draw` without knowing which screen it has.

## Build plan, step by step

There are 10 stages: setup, Iterations 2 to 9 (numbered to match the report), and a final change after Iteration 9. Each step (for example 2.3) is one prompt to me. I give the stub specification, you build it, and you test before we move on. Every iteration ends the same way: run the iteration's manual tests with screenshots, run the regression checklist, write the report section, then make a Git commit.

### Step 0 – Setup (report: sections 1.1–1.5 and 2)

- 0.1 Create the folders from the structure above, a `.gitignore` (`__pycache__/`, `data/*.db`, `data/error_log.txt`), `requirements.txt` (`pygame`) and a virtual environment. `pip install pygame`.
- 0.2 Copy the assets and the two content files listed above.
- 0.3 Write report sections 1.1 (iteration plan), 1.2 (tools: Python 3.11, Pygame, SQLite, hashlib, Git, VS Code), 1.3 (folder structure), 1.4 (coding standards) and 1.5 (testing approach), plus section 2 (proof of concept summary from Milestone 1).
- 0.4 First commit: `Iteration 0 - project setup and assets`.

### Iteration 2 – Structure, login, loading screen (report section 3)

SC1–SC3, Design tests 8–12. Tables: **Schools, Classes, Users**.

- 2.1 `config.py`: window size (1280 × 720), FPS, title, `PIXEL_SCALE`, `COLOURS` dictionary, folder paths, `MAX_LOGIN_ATTEMPTS = 3`, `LOCKOUT_SECONDS = 30`, `BUTTON_COOLDOWN_MS = 400`, username and password length limits.
- 2.2 `core/screen.py` class `Screen`: `__init__(self, game)`, `handleEvent(self, event)`, `update(self, dt)`, `draw(self, surface)`, all empty. `core/game.py` class `Game`: `__init__` (pygame init, window, clock, `self.database`, `self.assets`, `self.currentUser`, `self.currentScreen`, `self.overlay`, the `SCREENS` dictionary), `changeScreen(name)`, `openOverlay(screen)`, `closeOverlay()`, `run()` (the main loop: events → update → draw → flip), `quit()`. `main.py` creates the Game and runs it. **Check:** an empty window opens and closes.
- 2.3 `core/error_log.py` `logError(message)`. `core/assets.py` class `Assets`: dictionaries `images`, `fonts`, `sounds`; `getImage(path, scale=1)`, `getFont(size)`, `getSound(name)`, `makePlaceholder()`, `getFrames(path, frameWidth, frameHeight, scale)` (cuts a sprite sheet into a list).
- 2.4 `database/database.py` class `Database`: `__init__(path)` (connect, `row_factory = sqlite3.Row`, `PRAGMA foreign_keys = ON`, `createTables()`), `createTables()`, `addSchool`, `addClass`, `addUser`, `getUserByUsername`, `getUserById`, `recordFailedLogin`, `lockUser`, `resetFailedLogins`, `close`. `database/seed.py` `seedDemoData(database)`, which only runs when Users is empty.
- 2.5 `logic/auth.py`: `hashPassword(password)` and `checkPassword(password, storedHash)` (salted SHA-256 with `hashlib`, built in), `validateUsername`, `validatePassword` (each returns an error message or `None`), class `AuthService(database)` with `login(username, password)` → `(user, message)`. **Check:** try a few logins from a small throwaway script or the Python shell before the login screen exists.
- 2.6 `ui/button.py` class `Button`: `__init__(game, text, centre, size, onClick)`, `handleEvent(event)` (left click only, press and release inside, cooldown), `draw(surface)` (normal / hover / pressed / disabled images). `ui/text_input.py` class `TextInput`: `handleEvent` (typing, backspace, max length, focus on click), `draw` (shows `*` for passwords), `getText()`, `clear()`.
- 2.7 `screens/login.py` `LoginScreen(Screen)`: two TextInputs, a Login button and a message line. Tab and Enter keys. Calls AuthService, then `game.changeScreen("loading")`.
- 2.8 `sprites/character.py` class `Character` (play, update, draw, frame timings). `screens/loading.py` `LoadingScreen`: loads a few assets each frame while the knight runs along a progress bar, then goes to the main menu. A placeholder `screens/main_menu.py` with just a title.
- 2.9 Manual tests 8–12 with screenshots, report section 3, commit.

### Iteration 3 – Menus, settings, quit box, background, music (report section 4)

Design tests 1–7 and 20–34. Table: **Settings**.

- 3.1 `core/audio.py` class `Audio(assets)`: `playSound(name)`, `playMusic(file)` (does not restart a track that is already playing), `stopMusic()`, `setMusicVolume(v)`, `setSfxVolume(v)`, both kept between 0 and 1.
- 3.2 `ui/widgets.py` functions: `drawText`, `drawPanel`, `dimScreen`, `drawCoins`. `ui/background.py` class `ParallaxBackground(game, theme)`: 4 layers at different speeds, `update(dt)`, `draw(surface)`.
- 3.3 `ui/slider.py` class `Slider`: `clamp(value)`, `setFromMouse(x)`, `handleEvent`, `draw`.
- 3.4 Database: `getSettings(userId)` (creates the default row if missing), `saveSettings(userId, music, sfx)`. `Game.loginUser(user)` applies the volumes; `Game.logout()`.
- 3.5 `screens/main_menu.py`: student and teacher button sets. Screens not built yet are shown as disabled buttons. Character, class and coins panel.
- 3.6 `screens/settings.py` (two sliders, saved on Back). `screens/quit_confirm.py` overlay (Yes → quit, No → close overlay).
- 3.7 Manual tests 1–7 and 20–34 (include: slider stops at 0 and 1, volumes saved after logging out and back in). Regression checklist, screenshots, report section 4, commit.

### Iteration 4 – Choose your Quest and the typing game (report section 5)

SC5, SC7, Design tests 45–50. Tables: **Subjects, Texts**.

- 4.1 Database: `addSubject`, `addText`, `getSubjects`, `getRandomText(subjectId, difficulty, excludeTextId)`. The seed loads `content.py` (checking each table separately).
- 4.2 `logic/typing_engine.py` class `TypingEngine(text, difficulty, timeLimit)`: attributes position, score, lives, mistakes, streak, timeRemaining, isActive, isPaused, wordResults. Methods `getCurrentCharacter()`, `typeCharacter(ch)` returns "correct" / "wordComplete" / "mistake" / "outOfLives" / "finished" / "ignored", `registerMistake()`, `completeWord()`, `update(dt)`, `getAccuracy()`, `getWPM()`.
- 4.3 Check the typing engine by playing: score goes up per correct key, a mistake loses a life, accuracy and WPM look right. Check a new game never repeats the last passage.
- 4.4 `screens/mode_select.py`: subject buttons, difficulty buttons, Start (disabled until both are chosen). Saves the choice on `game`.
- 4.5 `sprites/enemy.py` class `Enemy` (frames, `takeHit(health)`, health bar). `screens/typing_game.py`: states countdown → playing → ended; draws the parchment and the text coloured by progress; HUD (hearts, timer, score, live WPM); sounds and music.
- 4.6 `screens/pause.py` overlay (Esc; the timer freezes). `screens/results.py` shows the stats with Play Again and Menu.
- 4.7 Manual tests, screenshots, report section 5, commit. Running out of lives just ends the game for now.

### Iteration 5 – Trivia penalty (report section 6)

SC8, Design tests 53–62. Table: **TriviaQuestions** (CHECK: no duplicate answers).

- 5.1 Database: `addTriviaQuestion`, `getTriviaQuestions(subjectId)`. The seed loads `trivia_content.py`.
- 5.2 `logic/trivia.py` class `Trivia(questionRow)`: `options` (shuffled), `correctIndex`, `chosenIndex`, `answer(index)` returns 0 or −10 (or `None` if already answered or the index is invalid), `isAnswered()`, `isCorrect()`. Function `chooseQuestion(database, subjectId, alreadyAsked)`.
- 5.3 TypingEngine gains `restoreLives()` and `addPoints(n)` (score never below 0).
- 5.4 `screens/trivia.py` overlay: 4 coloured answer buttons, keys 1–4, the right answer shown, Continue. The typing game opens it on "outOfLives" and applies the result when it closes.
- 5.5 Manual tests 53–62, regression checklist, report section 6 (including the "which penalty rule" decision), commit.

### Iteration 6 – Saving results, coins, leaderboards (report section 7)

SC4, SC9, Design tests 40–44. Tables: **GameSessions, WordProgress** (composite key).

- 6.1 Database: `saveGameSession(userId, stats, coins)` (INSERT the session, UPDATE Users.Coins, then one `commit()`), `getBestScore(userId)`, `countKnownWords(userId, words)`, `recordWord(userId, word, hadMistake)` (SELECT, then INSERT or UPDATE), `getLeaderboard(scope, user)` (JOIN + GROUP BY + MAX; scope "class" or "school").
- 6.2 `logic/progress.py`: `calculateCoins(stats)`, `normaliseWord(word)`, `validateStats(stats)` (clamps WPM 0–300, accuracy 0–100), `assignRanks(rows)` (1, 2, 2, 4), `processResults(database, user, stats)` returns a summary dictionary.
- 6.3 `screens/results.py` saves the game and shows coins earned, a personal best banner and new words. `screens/leaderboard.py`: Class / School tabs, podium for the top 3, a table for the rest.
- 6.4 Manual tests 40–44 (set up a tie on the leaderboard to show 1, 2, 2, 4), regression checklist, report section 7, commit.

### Iteration 7 – Cosmetic shop (report section 8)

Design tests 35–39 and 67. Tables: **ShopItems, Inventory** (UNIQUE UserID + ItemID).

- 7.1 Seed the shop items (the 13 original items). Database: `getShopItems(type)`, `getInventory(userId)`, `giveItem(userId, itemId, equipped)`, `buyItem(userId, item)` (`UPDATE Users SET Coins = Coins - ? WHERE UserID = ? AND Coins >= ?`, check `rowcount`, INSERT into Inventory, then one `commit()`), `equipItem(userId, item)`, `getEquippedKeys(userId)`.
- 7.2 `logic/cosmetics.py`: `DEFAULTS`, `CHARACTERS`, `THEMES`, `EFFECT_COLOURS`, `THEME_ENEMY`, `resolve(equipped)`. `logic/shop.py` class `Shop(database, userId)`: `ensureDefaults()`, `getCoins()`, `getItemState(item)` ("equipped" / "owned" / "forSale"), `buy(item)` and `equip(item)`, both returning `(success, message)`.
- 7.3 `ui/item_card.py` class `ItemCard(Button)`, which overrides only `draw`. `screens/shop.py`: category tabs, a 3 × 2 grid, a details panel with Buy / Equip.
- 7.4 The menu, game and background use the equipped character, theme, enemy and effect.
- 7.5 Manual tests 35–39 and 67 (boundary: set coins to 59 for a 60-coin item), regression checklist, report section 8, commit.

### Iteration 8 – Teacher dashboard and student accounts (report section 9)

SC10, Design tests 13–17. Table: **TeacherActions**.

- 8.1 Database: `getClassesForTeacher`, `getClassStatistics(classId)` (LEFT JOIN so students with no games still show), `getStudentSessions`, `getTrickyWords`, `updatePassword`, `deleteUser`, `logTeacherAction`, `getTeacherActions`.
- 8.2 `logic/teacher.py`: recursive `mergeSort(rows, key, descending)` with helper `merge(left, right, key, descending)`. Class `TeacherService(database, teacher)`: `getClassStats(classId)`, `addStudent(...)` (validates every field), `removeStudent(userId)`, `resetPassword(userId, newPassword)`, `cleanRow(row)`.
- 8.3 `ui/line_graph.py` `drawLineGraph(surface, rect, values, font)`.
- 8.4 Screens: `teacher_dashboard.py`, `statistics.py` (click a heading to sort), `student_detail.py` (graph + tricky words), `manage_students.py` (add form, reset, remove with confirmation).
- 8.5 Manual tests 13–17 (sort each column both ways, including equal values), regression checklist, report section 9, commit.

### Iteration 9 – Robustness and polish (report section 10)

Tests R1–R8.

- 9.1 `Game.run()` wraps each frame in `try/except Exception`. On an error it calls `logError` and switches to `screens/error_screen.py` (plain shapes and the default font; buttons Back to login and Quit).
- 9.2 `Game.__init__` opens the database inside `try/except sqlite3.DatabaseError`. If the file is damaged it is renamed to `.damaged`, a new one is made, and the login screen shows a message.
- 9.3 Check every asset loader: a missing image gives the placeholder, a missing sound is silent, a missing sprite sheet gives one placeholder frame.
- 9.4 Optional polish: `ui/particles.py` (sparks on a correct word, smoke on a mistake).
- 9.5 Manual tests R1–R8 (rename an image folder, delete a sound, write rubbish into the .db, and so on). Full regression run of every earlier test. Report section 10, commit.

### Changes after Iteration 9 – Longer games and new items (report section 11)

- 10.1 (report 11.1) Improvements found by using the finished game as a student and as a teacher. Record whatever you really change, for example "View Stats" on Manage Students, and the Back button returning to whichever screen opened the detail view.
- 10.2 (report 11.2) Game length: `GAME_LENGTHS` in config, a `GameLength` column with `CHECK IN (60, 300, 600)` on GameSessions (delete the old `typequest.db` so it is rebuilt), a length row on Choose your Quest, `TypingEngine.addPassage(text)` so 5 and 10 minute games continue with a new passage and a new monster, personal best and leaderboard for each length, leaderboard length buttons.
- 10.3 9 new shop items, `rarity(price)` (Epic 300+, Legendary 1000+), shop pages of 6 with < and > buttons.
- 10.4 Manual tests for each game length, report 11.2, final full regression (11.3), commit.

### Final write-up (report sections 12, 13 and appendices)

- 11.1 Section 12: a table of every validation check (field, type of check, where it happens: logic and/or database constraint).
- 11.2 Section 13: how to run the game (`python main.py`).
- 11.3 Appendix A: the final regression checklist with results. Appendix B: every source file.
- 11.4 Final video test: I record myself testing every feature from the video test plan, as a student and as the teacher. Note timestamps for each test so the report can point to them.

## Filling in the Word report

Each iteration section in `Type Quest - Implementation Main.docx` keeps the same subheadings. Fill them in at the end of each iteration, while the work is fresh.

| Subheading | What to put in it | Where it comes from |
| --- | --- | --- |
| Aim | 2–3 sentences: what this iteration adds, its SC numbers and Design test numbers | The build plan above |
| What I built | A table: file → class or function → what it does | Your stubs |
| Database changes | The CREATE TABLE code, with a bullet on each constraint and why it is there | `database/database.py` |
| Key code | 3–6 short snippets with an explanation of each (validation, algorithms, SQL with JOINs) | Your code |
| Assets created | Screenshot of the new images used and a list of the sounds | `assets/` |
| Testing | Manual test table with screenshots and an explanation of each, plus the regression checklist result | `evidence/itN/` |
| Failures and fixes | Each failure: what went wrong, the cause, the fix, the re-test | Your notes |
| Review | What works, stakeholder feedback, what comes next | Stakeholders |

**Changes from the example report wording.** Section 1 and each "Testing" heading describe automated GUI tests and a test driver. Rewrite these as: manual testing against the Design test plan with screenshots, regression by checklist, and recorded video. Replace the "one transaction" wording in Iterations 6 and 7 with: "both statements run, then a single `commit()` saves them together". Remove the `tools/` files from Appendix B.

**Keep a dev log.** Make a `docs/dev_log.md` and add a few lines to it after each step: what you built, what broke and how you fixed it. Failures and fixes are worth marks, so record them as they happen, not afterwards.

**Screenshots.** Save them as `evidence/it3/test21_settings_saved.png` and so on. Number the figures in Word as you insert them.

## Testing approach

All testing is manual (no automated unit tests): one manual test table for each iteration, a regression checklist, and a final video of me testing every feature.

**Setting up awkward tests.** Some tests need special data, for example a tie on the leaderboard or exactly 59 coins. Set this up with DB Browser for SQLite or a short throwaway script, and say in the report how the data was set up. Delete `data/typequest.db` to start again from the demo data.

**Test data types.** Label every test with one of: Normal, Erroneous, Boundary or Extreme.

**Manual test table (one for each iteration, in Word):**

| Test | Description | Data type | Expected | Actual | Pass? | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | Wrong password three times | Erroneous | Locked for 30 s | Locked, message shown | Pass | Fig 6 |

Use the Design test numbers. Number extra tests 2-T1, 2-T2 and so on, as in the example. A failure stays in the table: re-test it after the fix and add a row for the re-test.

**Regression.** Keep `docs/regression_checklist.md`: one line per finished feature (for example "alex / Quest123 logs in", "wrong password 3 times locks for 30 s"). Before every commit, go down the list in the game and tick each line. Only failures need a screenshot. Full regression with screenshots at the end of Iteration 9 and after the final changes.

**Final video test.** Use `Spec/Type Quest - Video Test Plan.docx`. Record the screen (Windows Game Bar: Win + Alt + R, or OBS) while I test every feature, as a student and as the teacher (`mrwheeler`). Save the videos in `evidence/qa/` and note the timestamp of each test. Stakeholder feedback for the Evaluation is collected separately, in each iteration's Review.

## Progress tracker

Tick each item when its code, tests, screenshots and report section are all done and committed.

- [ ] Step 0 – Setup, assets copied, report sections 1 and 2
- [ ] Iteration 2 – Structure, login, loading screen (report section 3)
- [ ] Iteration 3 – Menus, settings, quit box, background, music (section 4)
- [ ] Iteration 4 – Choose your Quest and typing game (section 5)
- [ ] Iteration 5 – Trivia penalty (section 6)
- [ ] Iteration 6 – Results, coins, leaderboards (section 7)
- [ ] Iteration 7 – Cosmetic shop (section 8)
- [ ] Iteration 8 – Teacher dashboard and accounts (section 9)
- [ ] Iteration 9 – Robustness and polish (section 10)
- [ ] Changes after Iteration 9 – Longer games, new items (section 11)
- [ ] Validation table, run instructions, appendices (sections 12, 13, A, B)
- [ ] Final video test of every feature
