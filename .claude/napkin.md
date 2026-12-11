# Napkin Runbook

## Curation Rules
- Re-prioritize on every read.
- Keep recurring, high-value notes only.
- Max 10 items per category.
- Each item includes date + "Do instead".

## User Directives
1. **[2026-12-11] User writes in Serbian (Latin script)**
   Do instead: reply in Serbian, Latin script; keep code, paths and commands as-is.
2. **[2026-12-11] Skills from GitHub go into the repo, not the home folder**
   Do instead: clone to scratchpad, check scripts for network/shell use, copy the skill folder into `.claude/skills/<name>/`, commit and push, then report what each skill does.

## Execution & Validation (Highest Priority)
1. **[2026-12-11] Cloud container is ephemeral; `~/.claude/skills` is lost**
   Do instead: install skills under `.claude/skills/` in this repo and commit them.
2. **[2026-12-11] Repo ships tests for some skills (e.g. founder-skill)**
   Do instead: run the upstream `tests/` with `python3 -I -m pytest -q` from the clone before installing.

## Domain Behavior Guardrails
1. **[2026-12-11] Overlapping skills installed (brand vs founder-brand, pricing-strategy vs founder-pricing)**
   Do instead: if the user says "founder" or names a skill, use that one; otherwise ask which they mean.
2. **[2026-12-11] `design` skill image generation needs GEMINI_API_KEY (or other provider key)**
   Do instead: do not call those scripts without a key; ask the user for one through request_credential.
