# To-do

The next steps for this project, in order. The bigger picture is in [ROADMAP.md](ROADMAP.md).

**Picking up work (people and AI sessions)**

1. Take the first open item that needs nothing and whose issue has the label `agent-ready`. Only Jon adds that label.
2. Check the item against the current code first. If it's wrong or already done, correct this file instead.
3. One item, one branch, one draft pull request. Put `Closes #<issue>` in it, and move the item to Done here in the same pull request.
4. If an earlier automated pull request is still waiting in this repository, stop. Don't start another.
5. Never merge, release, change secrets or settings, or call something tested that wasn't run. Say what was not tested.
6. Items that need Jon, hardware, Windows, a server, a live deploy or a decision wait for him. Prepare what you can and say so in the issue.

New ideas go in as proposals, at the end, marked "proposal" under From.

In this repository, never contact a real social network, even in a test. Use stand-ins. POST-03 to POST-09 wait for POST-01, because its answer could replace the code they describe.

## Open

### POST-01: Jon has said which version of the app this repository is for

- **Milestone:** M1
- **Needs:** Jon, decision
- **From:** review of Dec 29
- **Why:** The README, changelog and tests describe the April 2026 app. The code here was written on Oct 6, 2026 and has none of the functions the changelog names, such as `dispatch_single()` and `update_post_status()`. Either the April code should come here, or the guide and tests should be rewritten for the October code.
- **Where:** `app/`, `README.md`, `changelog.md`, `tests/test_verification.py`
- **Done when:** the choice is written in ROADMAP.md, and POST-03 to POST-09 are checked against the chosen code and marked with what they still need.
- **Issue:** none yet

### POST-02: The example settings file can be used as it is

- **Milestone:** M1
- **Needs:** nothing
- **From:** review of Dec 29
- **Why:** `.env.example` has a comment after a value: `DRY_RUN=true   # set to false to post live`. The service file in the README loads `.env` through systemd, which only treats a `#` at the start of a line as a comment, so the comment would become part of the value.
- **Where:** `.env.example`
- **Done when:** no line in `.env.example` has a comment after a value, the note sits on its own line above, and every setting name and value is otherwise unchanged.
- **Issue:** none yet

### POST-03: The app starts from a fresh clone

- **Milestone:** M1
- **Needs:** Jon, decision
- **From:** review of Dec 29
- **Why:** The connectors import `app/connectors/base.py` and `app/formatters/`, but the files are at `app/base.py` and `app/formatter/`. In a temporary copy with both put where the imports look, the app imported and served its front page.
- **Where:** `app/base.py`, `app/formatter/`, `app/connectors/`
- **Done when:** GitHub Actions installs `requirements.txt` and `python -c "import app.main"` succeeds.
- **Issue:** none yet

### POST-04: Dry run sends nothing

- **Milestone:** M2
- **Needs:** decision
- **From:** review of Dec 29
- **Why:** The settings load `DRY_RUN`, but nothing in the code reads it, so `DRY_RUN=true` would not stop a post. Do this together with POST-03 or before it.
- **Where:** `app/config.py`, `app/dispatcher.py`, `app/schemas.py`
- **Done when:** a test with stand-in platforms shows that nothing is sent when `DRY_RUN` is true or missing, and that the history marks the post as a dry run.
- **Issue:** none yet

### POST-05: The tests run by themselves in GitHub Actions

- **Milestone:** M1
- **Needs:** decision
- **From:** review of Dec 29
- **Why:** All 19 tests need a server already running on `localhost:8080`. On Dec 29, 2026 without one, 4 failed and 15 stopped with an error. Against a temporary copy with the imports fixed and running, 18 of the 19 still didn't pass, because they use `/api/posts` and `/api/events` and this code only has `/api/post`.
- **Where:** `tests/test_verification.py`, `.github/workflows/checks.yml`, README "Testing"
- **Done when:** `pytest` passes on a clean machine with no server, no network and no accounts, the workflow runs it, and no existing check was dropped without a line in the pull request saying why.
- **Issue:** none yet

### POST-06: A post can't be sent twice

- **Milestone:** M2
- **Needs:** decision
- **From:** review of Dec 29
- **Why:** A scheduled post stays "pending" while it is being sent, and the scheduler looks for pending posts every minute. With a slow stand-in platform, two scheduler runs sent the same post twice. It also went out again when saving the result failed after sending.
- **Where:** `app/queue.py`, `app/scheduler.py`
- **Done when:** both cases have a test showing one send, and a post that failed after sending is marked for a person to look at instead of retried.
- **Issue:** none yet

### POST-07: The history page and scheduling work

- **Milestone:** M1
- **Needs:** decision
- **From:** review of Dec 29
- **Why:** With the imports fixed in a temporary copy, `/logs` returned error 500 because `main.py` calls the template in a way the current Starlette no longer accepts. Scheduling from the form also returned 500, comparing a time without a zone to one with a zone, after the post had already been saved.
- **Where:** `app/main.py` (lines 54, 79 and 103), `requirements.txt`
- **Done when:** tests show `/logs` returns 200 with a post in it, and a scheduled post from the form and from the API is saved once and returns no error.
- **Issue:** none yet

### POST-08: The settings in the guide are the settings the app reads

- **Milestone:** M1
- **Needs:** decision
- **From:** review of Dec 29
- **Why:** The guide says `BLUESKY_APP_PASSWORD` and `FACEBOOK_PAGE_ACCESS_TOKEN`; the code reads `BLUESKY_PASSWORD` and `FACEBOOK_ACCESS_TOKEN`. `FACEBOOK_PAGE_ID` and `DATABASE_URL` have no effect. The guide uses port 8080, while `systemd.toml` and `main.py` use 8000.
- **Where:** `app/config.py`, `app/database.py`, `app/connectors/`, `.env.example`, `systemd.toml`, `README.md`
- **Done when:** a test loads `.env.example` with sample values and every setting reaches the part of the app that uses it, and one port is used everywhere.
- **Issue:** none yet

### POST-09: The history tells the truth about each platform

- **Milestone:** M2
- **Needs:** decision
- **From:** review of Dec 29
- **Why:** A post to a platform the app doesn't know was marked "completed" with nothing sent. When a connector crashes, the result is saved under the name "unknown". The history page shows neither the result per platform nor the error, and the form offers only three of the five platforms.
- **Where:** `app/dispatcher.py`, `app/queue.py`, `app/schemas.py`, `app/dashboard/templates/`
- **Done when:** tests show an unknown platform is refused, a crash is saved under its platform's name, and the history lists each platform with its result.
- **Issue:** none yet

### POST-10: One real test post per platform from a Raspberry Pi

- **Milestone:** M3
- **Needs:** Jon, hardware, live deploy
- **From:** proposal
- **Why:** Stand-ins can't show that a platform accepts the post. The README's setup steps have no dated test record in this repository either.
- **Where:** a new dated record under `docs/`, `README.md`
- **Done when:** the record lists the commit, the date and the result for each platform Jon uses, with no tokens or private account details in it.
- **Issue:** none yet

## Done

- POST-00: Roadmap, to-do list and a first automatic check (Dec 29, 2026)
