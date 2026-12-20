# local_claude_kit

Kurt's personal Claude Code setup (the "claude kit"): one set of instructions and skills,
installed the same way on every machine and every *work* cloud environment.

| | |
|---|---|
| `CLAUDE.md` | personal instructions — how to talk to Kurt, how he works, where new things go |
| `skills/new-project` | scaffold a new repo his way; runs the three placement questions |
| `skills/land` | commit → push → fast-forward `main` → report the SHA |
| `skills/templatize` | clean public template copy of a repo (for the "copy me" videos) |
| `skills/bot-report` | the standard daily report every bot sends to Kratos |
| `skills/film-check` | pre-recording checklist: clean room + privacy + footage review |
| `third-party/` | pinned, read-first copies of other people's skills (rules inside): ponytail, grilling, spec-plan, unslop, web-design-guidelines, emil-design-eng, slop-test. `CLAUDE.md` says when each loads |
| `cloud/setup.sh` | setup script for work cloud environments |

## Install / update

Clone once per machine, then re-run the installer after every `git pull`.

Windows (PowerShell), from the cloned folder:

```
powershell -ExecutionPolicy Bypass -File install.ps1
```

macOS / Linux / Git Bash:

```
bash install.sh
```

It copies `CLAUDE.md` and the skills into `~/.claude/` (Windows:
`%USERPROFILE%\.claude`). An existing personal `CLAUDE.md` that isn't the
kit's is backed up first. `-Uninstall` / `--uninstall` removes exactly what
the kit installed.

**Cloud sessions** can't see a computer's `~/.claude`. For each of Kurt's own
*work* environments (e.g. kratos), paste `cloud/setup.sh` into the
environment's setup script.

**Not for other people's projects.** The kit says "this is Kurt, talk to him
like this", so it doesn't go in the lychee environment (Angell's project has
its own `CLAUDE.md`). Someone else who wants their own kit gets their own
copy of this structure with their own `CLAUDE.md` — `/templatize` can make a
blank starter.

## The clean room (filming)

Filmed "from scratch" builds must get the same help a viewer with a fresh
account gets — none of this. So the kit is **never** installed in:

- the Windows profile used for recording,
- the "clean" cloud environment used for filmed cloud builds,
- the claude.ai account (account-level skills reach every session,
  including filmed ones) — which is why the kit installs per machine /
  per environment instead.

`/film-check` walks through it before every shoot.

## Finish hook

`hooks/verify_on_stop.py` is a Claude Code Stop hook: Claude can't end its turn
while a repo's checks fail. It isn't installed globally, because each repo has
its own checks. A repo opts in with three committed files, so cloud sessions
get them too:

- `.claude/hooks/verify_on_stop.py`: a copy of this file.
- `.claude/verify.json`: the checks (format in the script's docstring).
- A `Stop` entry in `.claude/settings.json` that runs the script with the
  repo's `.venv` Python. Copy it from kratos.

A check runs only when files under its `paths` changed since it last passed.
The same failure blocks at most twice, then the stop goes through with a
warning. Checks whose tools aren't installed are skipped with a note.

On as of 2026-12-02:
- kratos: dashboard type check and lint, plus a `tools/` compile.
- stockbot: pytest.
- video_editor: compile and import every module.

When this file changes, copy it into those repos.

## Changing the kit

Edit, commit, push (from any session). Machines pick it up on the next
`git pull` + install; cloud work environments on their next session.
