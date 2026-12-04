---
name: fresh-docs
description: Check that the documentation you're relying on is current. If your built-in knowledge, a cached note, a skill or plugin reference file, or a memory about a library, framework, SDK, CLI, API, cloud service or config format is more than 30 days old, look up the current official docs first and save what you find to a dated local cache. Use this whenever you're about to write or change code that calls a third-party package, give setup, install, upgrade or config steps, quote version numbers, flags, model IDs, pricing or limits, or explain how a tool "currently" works. Use it even when you feel sure: confident recall of an API that changed recently is exactly how outdated advice gets through. Skip it for the user's own code, language fundamentals and long-stable standards.
---

# Fresh docs

Information about libraries and services goes stale quickly: APIs get renamed, flags get deprecated, defaults change, new major versions ship. Advice that was right at training time can be wrong today, and the user can't tell, because it sounds just as confident. This skill sets one rule: **don't rely on documentation more than 30 days old for anything version-sensitive. Check current sources first, and keep what you learn in a dated cache so the next session can reuse it.**

## 1. Decide whether this needs a check

Check when the answer depends on something that changes between releases:

- function and class signatures, import paths, package names
- CLI commands and flags, config file schemas, environment variables
- installation, setup, upgrade and migration steps
- version numbers, compatibility tables, deprecations, defaults
- hosted services: endpoints, model IDs, pricing, quotas, limits, UI navigation

Skip the check for things that don't change, or where the code itself is the source of truth:

- the user's own code (read it instead)
- language fundamentals, standard algorithms, POSIX, HTTP and SQL basics
- long-stable standard library features (`Array.map`, Python `pathlib`, etc.)

Use judgment. A two-line answer about a stable API doesn't need a search. A `next.config.js` change, an Expo SDK upgrade or a call to a cloud SDK does.

## 2. Work out how old your sources are

Each source has an age. Compare it with today's date (in your system prompt):

| Source | How to find its age |
|---|---|
| **Built-in knowledge** | Your knowledge cutoff is in your system prompt. If today is more than 30 days past it, which is the normal case, treat built-in knowledge of version-sensitive details as stale. |
| **Doc cache** (`~/.claude/doc-cache/`) | Run `python <this-skill-dir>/scripts/doccache.py check <slug>`. It reads the `fetched:` date and reports FRESH, STALE or MISSING. |
| **Skill / plugin reference files** | Look for a "last updated" or version line in the file. Otherwise use the plugin's `installedAt`/`lastUpdated` in `~/.claude/plugins/installed_plugins.json`, or the file's modification date. |
| **Memory files, CLAUDE.md notes, vendored docs in the repo** | Use the date written in the note, or the file's modification date. |

When a source has no reliable date, treat it as stale.

**If the best source is 30 days old or less:** use it and carry on.
**If it's older than 30 days, or there isn't one:** go to step 3.

## 3. Pin the version the project uses

"Current docs" means docs for the version the user is actually on, which is often not the latest release. Before searching, check the manifest and lockfile (`package.json` / lockfile, `requirements.txt`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `*.csproj`, `Gemfile.lock`, `app.json` for the Expo SDK, etc.) or the installed CLI (`<tool> --version`).

- If the project pins an older version, get docs for that version. Mention when a newer major version exists and whether upgrading would matter for the task.
- If there's no project yet (a new setup or a general question), use the latest stable version and say which one.

## 4. Look it up

Go to primary sources first:

1. **Official docs** for that version: the vendor docs site or the repo's `docs/` folder.
2. **Changelog, release notes or migration guide.** This is the fastest way to find what changed since your knowledge cutoff, and often the only place renames and deprecations are spelled out.
3. **The package itself**, as a cross-check: the registry page (npm, PyPI, crates.io, NuGet), or type definitions and source in `node_modules` / `site-packages` if the package is installed. Installed type definitions are very reliable for signatures.

Avoid blog posts, Q&A answers and tutorials unless you can't find official docs. They're often older than your own knowledge. If you do use one, check its date.

Keep going until the outdated information is actually resolved. Don't stop early to save time. If sources disagree, or one detail is unclear (for example, docs saying one thing and the package registry another), keep checking until you can settle it. If you truly can't settle it, tell the user exactly what's unconfirmed. Thoroughness matters more here than speed, because a fast answer built on stale docs is the failure this skill exists to prevent.

Tools: use `WebSearch` to find the right page. Use `WebFetch`, or the `web-fetch` agent when there's no WebFetch tool, to read it. Use `gh` for GitHub repos and release notes. If a dedicated docs plugin or MCP server for that product is installed, use it. Ask the fetch for the specific facts you need (the signature of X, the flags of Y, what changed in Z), not a page dump.

## 5. Save it to the cache

Write a short note so later sessions can skip the search. Store notes in `~/.claude/doc-cache/`, or in `$DOC_CACHE_DIR` if that is set. Use one file per topic, with a lowercase hyphenated slug: `expo-router.md`, `stripe-node.md`, `nextjs-app-router.md`. If you need notes for two major versions at once, add the version to the slug: `react-native-0-76.md`.

```markdown
---
topic: Expo Router
version: "v6 (Expo SDK 55)"
fetched: 2026-11-19
sources:
  - https://docs.expo.dev/router/introduction/
  - https://expo.dev/changelog/sdk-55
---

## Key facts
- Facts you actually needed, stated precisely (signatures, flags, config keys, defaults).

## Changed since older versions
- Renames, removals, deprecations, new required steps. This is the most valuable section.

## Gotchas
- Anything surprising you ran into.
```

Keep notes short and factual: what you'd want to know next time, not a copy of the docs. When you refresh a stale note, rewrite it, update `fetched:`, and drop facts that are no longer true.

Use `python <this-skill-dir>/scripts/doccache.py list` to see what's cached and how old each note is.

## 6. Tell the user briefly

Tell the user in one line that you checked, especially when the check changed your answer:

> Checked current docs (expo-router v6, fetched today): `<Stack.Screen>` options moved to …, so I used the new form.

If the docs matched what you already knew, a short "verified against current docs" is enough.

## When you can't look it up

If you're offline, a search fails, or the docs are behind a login, don't quietly fall back to old knowledge. Say which details come from your built-in knowledge or a stale note and how old it is (for example, "as of June 2026"). Point out the parts most likely to have changed, and give the user the doc URL to confirm.
