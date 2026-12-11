# Mini SIEM

## What this is

A small Python web app for our team project. You paste fake log lines, the app stores them
and shows event counts, the top source IPs, and alerts for repeated failed logins.
It uses only made-up data (IPs from `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`).



## How to run it

The Mini-SIEM application is located in the `mini-siem` folder.

### With Docker

    docker run -d --name mini-siem -p 8080:8000 lurex225/team-03:v1

Then open http://localhost:8080.

Or build it yourself:

    docker build -t mini-siem:dev .

### Without Docker

The application can also be run directly with Python.

First, enter the folder:

    cd mini-siem

#### macOS / Linux

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python app.py

#### Windows (PowerShell)

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python app.py

Open the application in your browser:

http://127.0.0.1:5000

Run the tests from the `mini-siem` folder:

    python -m pytest
## Team

<!-- Each person adds ONE row in their first PR. All three GitHub usernames must be here. -->

| GitHub username | Parts |
|---|---|
| @Lurex225 | Log form, top IPs, README and CHANGELOG |
| @tadiwachihota877-byte | Parser, storage, review guide |
| @rafervi | Sample logs, event counts, alerts, glossary |

## How we work

- Every piece of work starts as an issue. Epics have the label `epic`.
- One issue, one branch (`feature/...` or `docs/...`), one pull request.
- The PR description says what and why and contains `closes #n`.
- Nobody pushes to `main`. Every PR needs 1 approval.
- Every PR adds one line to `CHANGELOG.md`.
- Commit messages say what changed ("Add parse_line for auth log format").
- Conflicts are solved on the laptop: merge `main` into the branch, fix, push.
- Reviews: see [docs/how-we-review.md](docs/how-we-review.md)

## Sources

| Date | Source | What we used it for |
|---|---|---|
| 2026-11-10 | Flask documentation | Routes, templates, forms |
| 2026-11-10 | Python docs: `sqlite3`, `ipaddress`, `collections.Counter` | Storage, IP validation, counting |

## Use of AI

We used Claude (Anthropic) in a chat. This table lists what it was used for and how we checked the result.

| Date | GitHub username | Tool | What for | How we checked it |
|---|---|---|---|---|
| 2026-11-09 | rafervi | Claude | Project idea (Mini SIEM), split of the work between us, drafts of issue texts and the README structure | We read the drafts, changed them to fit our repository and the assignment, and created the issues ourselves |
| 2026-11-10 | rafervi | Claude | Reference code for the parser, storage, detection, app and tests | We read the code and ran `python -m pytest` before committing it |
| 2026-11-17 | rafervi | Claude | Suggested shape of the MEDIUM and HIGH severity code and the test change in PR #5 | Ran `python -m pytest`, updated one test and added one for the new levels |
| 2026-11-09 to 2026-12-09 | rafervi | Claude | Explanations of Git and GitHub steps and error messages, drafts of plans and README text | Ran every command ourselves and checked the result on github.com |
| 2026-12-11 | tadiwachihota877-byte | ChatGPT | Drafted the architecture documentation and Mermaid diagram | Checked the documentation against compose.yaml, Dockerfile, db.py and app.py; ran git diff --check |
