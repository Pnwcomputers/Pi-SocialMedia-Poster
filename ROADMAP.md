# Roadmap

Pi-SocialMedia-Poster is a self-hosted web app for a Raspberry Pi that sends one post to Mastodon, Bluesky, Telegram, LinkedIn and Facebook, for people who don't want a paid service in between.

Last checked against the code: Dec 29, 2026. The next steps, in order, are in [TODO.md](TODO.md).

## Where it stands

**Works, with proof:** nothing yet for the code in this repository. Every Python file compiles, and that is all the automatic check covers so far.

**Not proven yet:**

- **The app doesn't start from a fresh clone.** On Dec 29, 2026, with Python 3.13 and the packages in `requirements.txt`, `import app.main` stopped with "No module named 'app.connectors.base'".
- **The guide and the code describe two different apps.** Everything under `app/` was added on Oct 6, 2026. The README, changelog and test suite describe the April 2026 version (1.0.1), with a retry queue, an event log and dry runs that this code doesn't have.
- **The 19 tests don't pass here.** They need a running server, and they call web addresses such as `/api/posts` and `/api/events` that this code doesn't have.
- Posting to any real account with this code.

## Milestones

### M1: The guide, the tests and the code are the same app

Someone who follows the README ends up with a running dashboard.

- **Status:** not started
- **Done when:** a fresh clone starts by following the README, and the test suite passes in GitHub Actions without a live server or real accounts.

### M2: It never posts by surprise

Test mode sends nothing, a post goes out once, and the history shows what really happened.

- **Status:** not started
- **Done when:** tests with stand-in platforms show that dry run sends nothing, that no post is sent twice, and that a post that reached nobody is never marked completed.

### M3: It's proven on a Raspberry Pi

Each platform has one real, dated test post behind it.

- **Status:** not started
- **Done when:** a dated record in the repository lists the result for each platform on a real Pi.

## Later

Ideas with no order yet. Nobody starts these until they move into a milestone.

- Instagram, which needs a Business account linked to a Facebook Page (README roadmap)
- LinkedIn Company Page posts, which need LinkedIn's approval (README roadmap)
- Post templates for recurring posts (README roadmap)
- Grafana dashboard over the post history (README roadmap)
- Warning before the Facebook token expires (README roadmap)
- More than one account per platform (changelog, "Planned")
- Picture uploads; the current form has no picture field and pictures sent through the API are dropped (review of Dec 29)
