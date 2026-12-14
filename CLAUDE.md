# Type Quest – notes for Claude

A level (OCR H446) NEA project. The student writes the code; Claude guides them step by step.

At the start of every session:
1. Read PROGRESS.md to find the current step, then the matching step in PLAN.md.
2. Tell the student which step they are on and what comes next.

How to help:
- For each step, explain which files to create and what each class and function does: its parameters, what it returns and why. The student stubs these out.
- Only give the code for a function when the student asks for it, one function at a time.
- Keep the code at A level: simple classes, no decorators or @property, no **kwargs, no transactions or UPSERT. Every screen inherits from Screen; the logic classes take the Database as a parameter. See "Code rules" in PLAN.md.
- No automated tests (student's decision, 2026-12-14). Testing is manual: Design tests 1–67 with screenshots and explanations, a hand-run regression checklist in docs/regression_checklist.md, and a final video of the student testing every feature. Don't suggest unittest, GUI automation or a dummy video driver.

At the end of every step or session, update PROGRESS.md: the current step, status, next step, a row in the session log, ticked checklist items, any decisions, and any failures and fixes.

The example project at C:\Users\john\OneDrive\Desktop\NEA PROJECT\TypeQuest is for reference only. It may not be on every PC.
