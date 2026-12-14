# Contributing

## Skill quality bar

1. **Trigger quality** — `description` must include clear when-to-use phrases.
2. **Actionable body** — steps the agent can execute, not essays.
3. **Progressive disclosure** — put deep material in `references/`, not in SKILL.md.
4. **No harness lock-in** — works with only `SKILL.md` present.
5. **Templates stay fillable** — no project-specific secrets or company names.

## Local test loop

1. Validate: `python3 scripts/validate.py` (frontmatter, file references, catalog IDs; CI runs it too)
2. Install: `./scripts/install.sh`
3. In Claude Code, Codex or Grok, run `/principal-software-architect`
4. Prompt: *"Review whether our messaging config should name the broker or the bus"*
5. Confirm the agent loads references only when needed and produces options + recommendation

## PR checklist

- [ ] `python3 scripts/validate.py` passes
- [ ] Frontmatter `description` updated if triggers change
- [ ] Behavior changes described in the PR, so they reach the release notes
- [ ] README install paths still accurate
