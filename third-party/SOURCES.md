# Sources of third-party skills

| Skill | Source | Version / commit | Read on |
|---|---|---|---|
| `ponytail`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`, `ponytail-review` | https://github.com/DietrichGebert/ponytail (`skills/`; named by ponytail.dev) | v5.3.3, `7801d061243d7b753bad0e0b3c057cd250b11755` | 2026-11-05 |
| `grilling` | https://github.com/mattpocock/skills (`skills/productivity/grilling/SKILL.md`) | `6634aff3416b6cd9cc6ac825ab68349096ff35eb` | 2026-12-20 |
| `unslop` | https://github.com/cursor/plugins (`pstack/skills/unslop/SKILL.md`, pstack 0.15.51) | `6e5454d3122958dd6a90e7299668a37cf2440ec3` | 2026-12-20 |
| `spec-plan` (own words) | ideas from https://github.com/addyosmani/agent-skills (`spec-driven-development`, `planning-and-task-breakdown`) | `6d9652ef3c1d10676d2bd61284e66c86cd3c6b41` | 2026-12-20 |
| `web-design-guidelines` | https://github.com/vercel-labs/agent-skills (`skills/web-design-guidelines`); rules = vercel-labs/web-interface-guidelines@434b7f9 | `18e8440f8e9eebe072fe1617bf19af957e942a97` | 2026-12-20 |
| `emil-design-eng` | https://github.com/emilkowalski/skills (`skills/emil-design-eng`) | `82d613b20ae1ef6e8c1951232d8f8edabf784f95` | 2026-12-20 |
| `slop-test` (own wrapper) | `references/gates.md` from https://github.com/Nutlope/hallmark; `references/operate.md` from https://github.com/pbakaus/impeccable | `04977e15f3dfd6ee4b74c887dac3eb52665d6c92` / `ba1ff6f68a9f5ac8b0ef3275214765a0ec41a83f` | 2026-12-20 |

## Ponytail notes

- **Skills only, copied unmodified.** MIT; license in `LICENSE-ponytail`.
- **Deliberately not installed: the plugin.** It adds hooks and a band UI that
  log each turn to a local CSV by default, offer an optional webhook and can
  auto-update, which rule 4 forbids. Those files were skimmed and searched for
  this decision, not reviewed line by line. Review them first if that changes.
- **What that costs:** no hook injects it, so the kit's `CLAUDE.md` tells
  Claude to load `/ponytail` (full) at every session start (always on since
  2026-11-13). It relies on Claude following that line, and it doesn't reach
  subagents. A level change lasts only for the session.
- **`/ponytail-help` describes the plugin:** its band, auto-activation, config
  and auto-update sections don't apply here. Don't enable auto-update.
- **Savings claims:** `/ponytail-gain` shows the authors' own benchmark (53%
  less code, 26% lower cost). Independent test, as noted when this was on the
  wanted list: JetBrains measured ~15% less code / ~10% lower cost over 80 tasks.

## Build-kit notes (added 2026-12-20)

Vetted from Kurt's reel reviews (kratos `state/instagram_saves.md`): every
pinned file read; copies checked byte-for-byte against the clone.

- **grilling:** MIT (`LICENSE-mattpocock-skills`), unmodified. Not the
  plugin: it updates itself by default.
- **unslop:** MIT, Lauren Tan (`LICENSE-pstack`), unmodified, from Cursor's
  repo, not the backnotprop/pstack mirror. `disable-model-invocation: true`,
  so only Kurt can invoke it by typing `/unslop`; the kit `CLAUDE.md` has Claude read the file and apply it instead. Kurt's `writing.md` wins where
  they disagree (rule 13 bans em dashes).
- **spec-plan:** no upstream text, credit line in the file. Changed from the
  first draft so it stops for approval only on decisions that are Kurt's.
- **web-design-guidelines:** MIT (folder `LICENSE`, from
  web-interface-guidelines). Its "Updating" section lists curl/gh steps; it
  says never to fetch rules at review time.
- **emil-design-eng:** MIT, 1 of Emil Kowalski's 23 skills, unmodified. Its
  link to `../choreograph/` dangles (not pinned).
- **slop-test:** own wrapper over two unmodified references: Hallmark's
  gates (MIT) and impeccable's operate mode (Apache-2.0, licence included;
  its NOTICE covers files not copied). Hallmark's scripts, hooks and image
  generation and impeccable's downloaded binary and hooks are deliberately
  not installed.
- **Looked at and skipped:** impeccable as a skill (downloads a binary,
  hooks), Hallmark's full skill (66 MB, hook installer, Together AI calls),
  Addy's code-review and Cursor's thermo-nuclear review (covered by
  ponytail-review, the verifier and `/code-review`; thermo-nuclear pulls
  against ponytail), pstack `no-comments` (would delete `shortcut:`
  comments), Vercel react-best-practices (no LICENSE file in the repo),
  awesome-design-md (a 4 MB brand library: link only), Cloudflare
  security-audit (1-2.5 h, $17-51 a run: run once in a throwaway session,
  not a default), SkillSpector (a 5.8 MB scanner, not a skill: run from a
  throwaway venv before reading a new skill; `--no-llm` needs no keys but
  sends package names to api.osv.dev).
