# Team project

<!-- Replace the title with your project name. -->

## What this is

<!-- One or two sentences: what does your app do, and who is it for?
Right now it is the example "Things to bring". Replace it with your topic. -->

## How to run it

You need Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000 in your browser. Stop it with `Ctrl+C`.

The entries are kept in memory: after a restart the list is empty again.

## Team

<!-- One row per person: GitHub username and what you mainly take care of.
No real names: this repository is public. -->

| GitHub | Role |
|---|---|

## How we work

<!-- How your team uses Git. For example:
- one branch per issue, named after it: `12-add-glossary`
- every pull request needs one approval from another team member
- the author merges after the approval
- every pull request adds a line to CHANGELOG.md
-->

## Sources

| Date | Source | What we used it for |
|---|---|---|
| 2026-11 | assessment-1-team-project.md (course material) | Requirements and checklist for Assessment 1 |
| 2026-11 | ten-steps-to-stage-1.md (course material) | Order of the steps for Stage 1 |
| 2026-11-18 | Professor's message about README and docs/ | Where the six README sections and the docs pages go |
| [date] | Course videos 06 and 07 in Teams | [only if you watched them: fetch, pull, push, pull requests, conflicts] |
| [date] | RFC 5737, IPv4 address blocks for documentation | We used only addresses from 192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24 as fake IPs in the sample logs |
| [date] | [Python or Flask documentation, only if you used it] | [which function or feature, for example the sqlite3 module] |

## Use of AI

We used Claude (Anthropic) in a chat. Here is what for and how we checked it.

| Date | Tool | What for | How we checked it |
|---|---|---|---|
| 2026-11-09 to 2026-11-19 | Claude | Project idea (Mini SIEM), split of the work between us, drafts of issue texts, the README structure, and a presentation script | [for example: we read it, changed it to fit our repo and the assignment, and created the issues ourselves] |
| 2026-11-09 to 2026-11-19 | Claude | Explanations of Git and GitHub commands and error messages (branches, push, conflicts, tags) | We ran every command ourselves and checked the result on github.com |
| 2026-11-10 | Claude | Reference code for the parser, storage, detection, app and tests [adjust to what is true] | [what you did: read it, ran python -m pytest, rewrote which parts] |
| 2026-11-17 | Claude | Suggested shape of the MEDIUM and HIGH severity code and the test update in PR #5 | Ran python -m pytest, [what you changed yourself] |
| [date] | Claude | [Draft of docs/glossary.md, only if it is part of what you submit] | [how you checked or rewrote it] |
