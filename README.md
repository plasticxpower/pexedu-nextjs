PEXEDU - Educational Pexeso (Memory Match) Game

Overview

- Next.js web app with mobile-first UI and bilingual (en/cs) interface.
- Data pipeline: a single Python script scrapes Britannica for 5 animal groups.
- Game features: 12/18/24 grid, deck of matched pairs, timer, moves, restart.

Directory Layout (initial)

- app/ (Next.js App Router; to be created by Agent A)
- components/
- lib/game/
- lib/i18n/
- data/animals.mock.json (temporary)
- public/animals/.keep
- scripts/animals_builder.py (single data script)
- scripts/seeds/*.txt (scientific names per group)
- .github/workflows/deploy.yml (CI placeholder)
- .gitignore (includes .bak rules)

Agents and Responsibilities

- A: Project & DevOps (Next.js scaffold, CI/CD)
- B: Data Pipeline (single script, Britannica, dedupe/validate)
- C: Game Logic (pure TS engine)
- D: UI/UX (mobile-first components/pages)
- E: i18n (en/cs wiring)
- F: QA/Testing (unit/integration/e2e, schema checks)

Contracts

- Data JSON: data/animals.json with non-empty fields, 30 items per group, images under public/animals/<group>/.
- Game API: createGame, flip, restart using lib/game/types.ts.

Getting Started

1) Initialize Next.js (Agent A):
   npx --yes create-next-app@latest . --ts --eslint --app --src-dir --import-alias @/* --tailwind

2) Run data script (Agent B) after implementing:
   python scripts/animals_builder.py build --groups mammals fish amphibians reptiles birds

3) Dev server:
   npm run dev

Backup-and-Ignore Policy (.bak)

- Never commit .bak files. See .gitignore. Rename deprecated files to .bak and exclude from runtime.


