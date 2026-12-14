# Guide for agents

This file explains how to change Humanizer without breaking its package or prompt.

## What this repo contains

Humanizer is an agent skill written in Markdown. `SKILL.md` is the prompt that agents read. The repo has no build step.

This repo is feronovak/humanizer, a fork of blader/humanizer. It follows upstream's layout and adds the files under `references/`, which `SKILL.md` loads on demand.

Keep the skill portable. Do not write instructions that limit it to one or two agent tools.

## Key files

- `SKILL.md` at the repo root is the source of truth. It contains portable YAML metadata, editing instructions and 25 patterns grouped in six sections.
- `references/` holds files `SKILL.md` loads on demand: `language-overlay-slovak.md`, `hybrid-input.md` and `transition-coherence.md`. A new language goes in `references/language-overlay-<lang>.md`.
- GitHub CLI reads a copy at `skills/humanizer/SKILL.md` with `skills/humanizer/references/`. After editing the root prompt or a reference, run `cp SKILL.md skills/humanizer/SKILL.md && rm -rf skills/humanizer/references && cp -R references skills/humanizer/`. Keep the copy out of ZIP downloads via `.gitattributes`.
- `NOTICE` records the upstream attribution and the fork's own work. `docs/` holds the fork's earlier design and plan as history.
- `README.md` explains installation, use, and patterns.
- `CHANGELOG.md` holds the release notes, newest first. Old notes keep the pattern numbers their release used.
- `.claude-plugin/plugin.json` describes the Claude plugin and points its skill loader at the root `SKILL.md`.
- `.claude-plugin/marketplace.json` lets users add this repo as a Claude marketplace.
- `.cursor-plugin/plugin.json` describes the Cursor plugin. Omit a `skills` path so Cursor loads the root `SKILL.md`.
- `package.json` makes the repo a pi package. Its `pi.skills` entry points at the repo root so pi loads the root `SKILL.md`. Do not add a `version` field; pi installs from git.
- `agents/openai.yaml` holds the display name, short description, and default prompt for OpenAI-compatible agents.
- `scripts/validate-package.py` checks package files and shared values. [Editing checks](tests/edits.md) cover behavior.

## Rules for changes

Keep `SKILL.md` and `README.md` in sync.

- **Patterns:** Patterns are numbered from 1 without gaps, strongest and most frequent first. A new tell earns a pattern only when no existing pattern already implies it; prefer folding it into an existing pattern. If you add, remove, or renumber a pattern, update the README tables, the README section title, and every §reference. The validator derives the count from the headings and checks that README pattern names match them.
- **Version:** Keep the same version in `SKILL.md` under `metadata.version`, the first `CHANGELOG.md` heading, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, and `.codex-plugin/plugin.json`. Fork releases use the upstream version they build on plus `-fn.N`, such as `5.0.0-fn.1`. Do not add a top-level `version` field to the skill.
- **Compatibility:** Keep install and use instructions neutral across agents. Names such as Claude Code, Cursor, OpenCode, and Codex are examples, not limits.
- **Description:** The plugin manifests use the first sentence of the `SKILL.md` description.
- **Length:** Every word of `SKILL.md` is read on each use. The validator caps it at 5,500 words; a change that adds words should earn them. Material only some edits need belongs in `references/`.
- **Fork rules:** The fork has no passive-voice pattern, and it never adds facts, numbers, names, examples or anecdotes that aren't in the input. Examples must follow the same rule. Pattern references in `references/` use the `SKILL.md` numbers.
- **History:** Add a short `CHANGELOG.md` note for any behavior change or non-obvious fix.
- **Checks:** Before publishing, run `python3 scripts/validate-package.py`, `npx skills add . --list`, `claude plugin validate .`, and `gh skill publish ./skills --dry-run`.

## Writing style

Use Plain Language in code comments, prompts, documentation, descriptions, validation messages, and progress reports.

- Lead with the main point.
- Use common words and active voice.
- Keep sentences and paragraphs short.
- Use one term for the same item.
- Use `must` for requirements.
- Use headings, lists, and tables when they help the reader.
- Remove repeated or unnecessary words.
- Limit acronyms and explain technical terms.
- Avoid double negatives.
- Keep exact identifiers, commands, paths, schema fields, quotations, watched phrases, and behavior-bearing examples.
- Keep the full technical meaning.

## Editing the skill

- Keep the YAML metadata valid.
- Treat the prompt below the metadata as the product.
- Prefer a short, clear instruction over another exception or repeated explanation.
