# fresh-docs

A [Claude Code](https://claude.com/claude-code) skill that stops Claude from giving outdated advice about libraries, frameworks, SDKs, CLIs and cloud services.

Advice about third-party tools that was right when the model was trained can be wrong today, and it sounds just as confident. This skill sets one rule:

> **Don't rely on documentation more than 30 days old for anything version-sensitive. Check current official sources first, and save what you learn to a dated cache so the next session can reuse it.**

## What it does

When Claude is about to write code against a third-party package, give install/setup/upgrade steps, or quote versions, flags, model IDs, pricing or limits, the skill has it:

1. **Decide whether a check is needed.** Version-sensitive details get checked. Your own code, language fundamentals and long-stable APIs don't.
2. **Work out how old each source is.** That covers built-in knowledge (from the knowledge cutoff), cached notes, plugin reference files and memory notes.
3. **Pin the version your project actually uses**, from `package.json`, lockfiles, `pyproject.toml`, `go.mod`, `app.json`, and so on.
4. **Look it up**, starting with official docs, then changelogs and migration guides, then the package registry and installed type definitions.
5. **Save a short dated note** to `~/.claude/doc-cache/<slug>.md`.
6. **Tell you in one line** that it checked and what changed.

If it can't look something up, it says which details come from stale knowledge instead of quietly falling back to them.

## Install

### As a plugin (recommended)

In Claude Code:

```
/plugin marketplace add JoeM10/fresh-docs
/plugin install fresh-docs@fresh-docs
```

### As a plain skill

Copy the skill folder into your personal skills directory:

```sh
git clone https://github.com/JoeM10/fresh-docs.git
cp -R fresh-docs/plugins/fresh-docs/skills/fresh-docs ~/.claude/skills/
```

## The doc cache

Notes go in `~/.claude/doc-cache/`, one Markdown file per topic, with a `fetched:` date in the front matter. To keep them somewhere else, set `DOC_CACHE_DIR`.

The bundled helper script (Python 3.9+, no dependencies) reports each note's age:

```sh
python plugins/fresh-docs/skills/fresh-docs/scripts/doccache.py list              # every note and its age
python plugins/fresh-docs/skills/fresh-docs/scripts/doccache.py check expo-router # FRESH / STALE / MISSING
python plugins/fresh-docs/skills/fresh-docs/scripts/doccache.py dir               # print the cache directory
```

`check` exits 0 for FRESH, 1 for STALE and 2 for MISSING. Both `check` and `list` accept `--max-age DAYS` (default 30).

## Evals

`plugins/fresh-docs/skills/fresh-docs/evals/` holds three test cases:

| Case | What it checks |
|---|---|
| `new-nextjs-setup-no-cache` | With nothing cached, looks up current Next.js docs and saves a note |
| `stale-expo-cache-refresh` | Notices a cached note older than 30 days and refreshes it |
| `fresh-tailwind-cache-reused` | Reuses a fresh cached note without searching the web |

Some graders hard-code **2026-11-19** as "today", and the cached fixture notes are dated relative to that day. If you run the evals on a later date, update those dates.

## License

[MIT](LICENSE)
