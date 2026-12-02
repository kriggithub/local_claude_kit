#!/usr/bin/env python3
"""Stop hook: Claude can't end its turn while this repo's checks fail.

Canonical copy: kriggithub/local_claude_kit `hooks/verify_on_stop.py`. Each repo
that opts in keeps a copy at `.claude/hooks/verify_on_stop.py` (committed, so
cloud sessions have it), its checks in `.claude/verify.json`, and the Stop hook
in `.claude/settings.json`. See the kit README, "Finish hook".

.claude/verify.json:
  {"checks": [
    {"name": "tests",
     "paths": ["stockbot", "tests"],            # what counts as "the code changed"
     "cwd": ".",                                # relative to the repo root
     "cmds": [["{python}", "-m", "pytest", "-q", "-x"]],
     "timeout": 300,                            # seconds, per command
     "requires_paths": ["dashboard/node_modules"],   # optional: skip if missing
     "requires_modules": ["pytest"]}            # optional: skip if not importable
  ]}

How it decides:
- A check runs only when the files under its `paths` changed since it last
  passed (a content fingerprint kept in `.git/claude-verify.json`). A turn that
  touched no code costs nothing.
- A failing check blocks the stop and hands Claude the tail of the output.
- The same failure (same files) blocks at most twice. After that the stop goes
  through and Kurt sees a warning, so a check Claude can't fix never traps the
  session in a loop. Changing the files starts the count again.
- A check whose tools aren't installed here (e.g. a cloud session with no
  node_modules) is skipped with a note to Kurt, not failed.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

MAX_BLOCKS = 2
TAIL_LINES = 40


def _git(root: Path, *args: str, data: bytes | None = None) -> str:
    r = subprocess.run(["git", *args], cwd=root, input=data, capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else ""


def fingerprint(root: Path, paths: list[str]) -> str:
    """Hash of every tracked or untracked (not ignored) file under `paths`."""
    listed = _git(root, "ls-files", "-co", "--exclude-standard", "-z", "--", *paths)
    names = sorted({n for n in listed.split("\0") if n and (root / n).is_file()})
    if not names:
        return ""
    blobs = _git(root, "hash-object", "--stdin-paths", data="\n".join(names).encode())
    return hashlib.sha1(("\n".join(names) + "\n" + blobs).encode()).hexdigest()


def state_path(root: Path) -> Path | None:
    gd = _git(root, "rev-parse", "--git-dir").strip()
    return (root / gd / "claude-verify.json") if gd else None


def load(p: Path | None) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8")) if p else {}
    except (OSError, ValueError):
        return {}


def run_check(root: Path, check: dict) -> tuple[bool, str]:
    cwd = root / check.get("cwd", ".")
    env = dict(os.environ)
    env["PATH"] = os.pathsep.join([str(cwd / "node_modules" / ".bin"), env.get("PATH", "")])
    for cmd in check["cmds"]:
        cmd = [sys.executable if a == "{python}" else a for a in cmd]
        exe = shutil.which(cmd[0], path=env["PATH"]) or cmd[0]
        shown = " ".join(cmd)
        try:
            r = subprocess.run([exe, *cmd[1:]], cwd=cwd, env=env, capture_output=True,
                               timeout=check.get("timeout", 300))
        except subprocess.TimeoutExpired:
            return False, f"`{shown}` timed out after {check.get('timeout', 300)} s"
        except OSError as e:
            return False, f"`{shown}` couldn't start: {e}"
        if r.returncode != 0:
            out = (r.stdout + b"\n" + r.stderr).decode("utf-8", "replace").strip().splitlines()
            tail = "\n".join(out[-TAIL_LINES:])
            return False, f"`{shown}` exited {r.returncode}:\n{tail}"
    return True, ""


def missing_tools(root: Path, check: dict) -> str:
    for rel in check.get("requires_paths", []):
        if not (root / rel).exists():
            return f"{rel} isn't here"
    for mod in check.get("requires_modules", []):
        if importlib.util.find_spec(mod) is None:
            return f"Python module {mod} isn't installed"
    return ""


def main() -> int:
    try:
        sys.stdin.read()                      # hook input; nothing in it is needed
    except OSError:
        pass
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    cfg_file = root / ".claude" / "verify.json"
    if not cfg_file.exists():
        return 0
    checks = json.loads(cfg_file.read_text(encoding="utf-8")).get("checks", [])
    sp = state_path(root)
    state = load(sp)

    blocking, warnings = [], []
    for check in checks:
        name = check["name"]
        fp = fingerprint(root, check.get("paths", ["."]))
        prev = state.get(name, {})
        if not fp or prev.get("passed") == fp:
            continue
        why = missing_tools(root, check)
        if why:
            warnings.append(f"{name}: not checked ({why})")
            continue
        if prev.get("failed") == fp:                       # same files, same failure
            ok, detail = False, prev.get("detail", "")
            blocks = prev.get("blocks", 0)
        else:
            ok, detail = run_check(root, check)
            blocks = 0
        if ok:
            state[name] = {"passed": fp}
            continue
        if blocks >= MAX_BLOCKS:
            warnings.append(f"{name}: still failing after {MAX_BLOCKS} tries, let through")
            state[name] = {"failed": fp, "detail": detail, "blocks": blocks}
            continue
        state[name] = {"failed": fp, "detail": detail, "blocks": blocks + 1}
        blocking.append(f"[{name}] {detail}")

    if sp:
        try:
            sp.write_text(json.dumps(state, indent=2), encoding="utf-8")
        except OSError:
            pass

    if blocking:
        reason = ("This repo's checks fail, so the work isn't done yet. Fix what's below, "
                  "then finish. If it can't be fixed now, say so plainly to Kurt with what's "
                  "broken and why (a check that keeps failing on the same files is let "
                  f"through after {MAX_BLOCKS} tries).\n\n" + "\n\n".join(blocking))
        print(json.dumps({"decision": "block", "reason": reason}))
    elif warnings:
        print(json.dumps({"systemMessage": "Finish checks: " + "; ".join(warnings)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
