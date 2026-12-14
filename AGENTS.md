# Repository guidance for agents

This repository ships one Agent Skill, in `skills/principal-software-architect/`.
Users install it with `npx skills add` or `scripts/install.sh`. Run
`python3 scripts/validate.py` and `bash scripts/test_install.sh` before opening a
pull request.

## Code Review Rules

### Catalog IDs are a public contract

- Flag a pull request that renames, removes or changes the meaning of a catalog
  ID (`P-*`, `X-*`, `G-*`, `MS-*`, `CC-*`, `ALG-*` and the others) or of a
  baseline line format. Saved reviews and ADRs refer to them.
  Safe path: add a new ID, or state in the pull request that it needs a major
  version.

### Source digests paraphrase

- Flag passages that look copied from a book or article, and rules credited to a
  source that does not support them.
  Safe path: state the rule in our own words and cite author and title.

### The installer only touches its own folders

- `scripts/install.sh` deletes the destination before copying. Flag any change
  that could make it delete or write outside a harness's
  `principal-software-architect` skill folder or agent file, or ignore
  `INSTALL_*=0`.
