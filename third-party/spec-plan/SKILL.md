---
name: spec-plan
description: >
  Pin down what to build before building it: assumptions, testable success
  criteria, limits, then a short ordered task list. Use when starting a new
  project, feature or change that touches several files, when the request is
  vague, or when the user says "spec", "PRD", "plan this" or "break this
  down". Not for one-file fixes, and not for planning the day or week
  (/plan-day, /plan-week).
---

<!-- Rewritten in own words from the ideas of spec-driven-development and
planning-and-task-breakdown in https://github.com/addyosmani/agent-skills
@6d9652ef3c1d10676d2bd61284e66c86cd3c6b41 (MIT, (c) 2025 Addy Osmani).
No text copied. -->

# Spec, then plan

Size the spec to the work. A small feature gets ten lines in chat; a new
project gets a file. Ponytail still applies: the spec names the smallest
version that does the job, and parks the rest.

## 1. Spec

1. **Assumptions first.** List what you are assuming (platform, data,
   hosting, who uses it). Facts you can look up, look up. Ask only about
   choices. If several choices hang on each other, use `/grilling`.
2. **Turn wishes into checks.** "Make it faster" becomes "page loads in
   under 2 s on a phone". Each success criterion must be something a
   reviewer can test or read back. These criteria are the "done" that the
   verification loop hands to the verifier.
3. **Write it down**, with these parts and nothing more:
   - Goal: what, for whom, why.
   - Success criteria: the checks from step 2.
   - Limits: always do / ask first / never. Secrets stay out of code,
     commits and chat, every time.
   - Not now: ideas cut from this version, one line each, so they are kept
     and not built.
   - Open questions.
4. **Stop only for open decisions.** If a choice in the spec is genuinely
   the user's (scope, money, anything outward-facing) and still open, show
   the spec and end the turn. If the user already said to go ahead, or
   every choice has a sensible default, state the spec in a few lines and
   carry on.

New idea mid-build: add it to "Not now" and keep going. A change to
something already shipped gets its own short spec (current behavior, new
behavior, what must not change), not an edit of the old one.

## 2. Plan

1. Read the code the work touches. Reuse what is there.
2. Cut the work into **vertical slices**: each task delivers one thing that
   works end to end and can be checked on its own. Not "all the database,
   then all the UI".
3. Each task: one-line goal, acceptance check, how to verify (command, page,
   read-back), files likely touched. A task touching more than about five
   files, or needing "and" in its title, is two tasks.
4. Order by dependency, riskiest first. Mark a checkpoint every two or three
   tasks where tests run and the user can look.
5. If an unfinished plan already exists for other work, ask before replacing
   it.

Same rule as the spec: stop for a yes only if the plan holds a decision
that is the user's to make; otherwise show it briefly and start.
