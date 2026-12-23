---
name: eggie-rules
description: Use when a project in ~/projects has no AGENTS.md or CLAUDE.md, when an imported repository is about to be worked on for the first time, or right after the stack of a new project has been chosen — before the first line of code is written or changed in it. Also use when the owner asks to "set up rules" or "document the project", when two sessions have visibly worked differently on the same project, or when its AGENTS.md is longer than 200 lines.
---

# Writing the rules of the house

Two coding agents share this VM (Claude Code and Codex) and neither remembers the last
session. Rules that are not written down are re-decided every time: one session writes
tests for coverage, the next deletes them; one commits after each step, the next leaves a
week of work uncommitted. `AGENTS.md` is where the project says how it is worked on.

`AGENTS.md` is the source. `CLAUDE.md` contains one line, `@AGENTS.md`, so both agents read
the same file. The project's documents live next to it:

| File | Holds | Written by |
|---|---|---|
| `AGENTS.md` | how this project is worked on | this skill |
| `CLAUDE.md` | `@AGENTS.md` | this skill |
| `docs/brief.md` | what the owner asked for | `eggie-brainstorm`, or this skill when reconstructing |
| `docs/stack.md` | what it is built with and why | `eggie-stack`, or this skill when detecting |
| `docs/audit.md` | what shape the project is in, and what was checked | `eggie-audit` |
| `docs/specs/`, `docs/plans/` | one file per change | `eggie-brainstorm`, `eggie-plan` |

## Which path

**`AGENTS.md` is longer than 200 lines** → *A file that has grown* below.
**The project already has code** → *Existing project* below. Otherwise → *New project*.

## New project

`docs/brief.md` and `docs/stack.md` exist (if not, **use `eggie-brainstorm`** and
**`eggie-stack`** first).

1. Copy `assets/AGENTS.md` to the project root and fill every section from the brief, the
   stack record and the recipe `eggie-stack` used: the exact run, migration and admin-user
   commands, the folder layout the scaffold produced. Take only what this project uses, and
   point at the brief and the stack record instead of repeating them. Remove sections that do
   not apply and every `<!-- … -->` hint.
2. Write `CLAUDE.md` containing exactly `@AGENTS.md`.
3. `git init` if the folder is not a repository; write `.gitignore` from the recipe; commit
   everything so far as "Project set up: <stack in three words>".

Then hand back to **`eggie-setup`**, which continues with `eggie-plan`.

## Existing project

An imported repository was written by someone else with their own habits. Learn them before
writing anything; the rules must describe this project, not a generic one.

1. **Explore**, without changing anything: manifests (`package.json`, `requirements.txt`,
   `composer.json`, `Gemfile`…), entrypoints, how it is run and tested (`Makefile`, scripts,
   CI files), folder layout, migrations, existing `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`,
   `README`.
2. **Reconstruct `docs/brief.md`** from what the code does — the same sections
   `eggie-brainstorm` writes — and say it back to the owner in plain words: "As far as I can
   see, this tracks orders for the shop and staff enter them by hand. Is that right, and is
   anything missing?" Write the file after the answer, marking anything the owner corrected.
3. **`docs/stack.md`** with `Detected, not chosen.` as its first line, unless `eggie-stack`
   already wrote it (imports without a compose file go through that skill first).
4. **`AGENTS.md`**:
   - none exists → the template, filled from what you found; the *Conventions* section quotes
     the project's own commands (`make test`, its migration command), not the recipe's.
   - one exists (or a `CLAUDE.md` with content) → keep it whole and append a block between
     `<!-- eggie:begin -->` and `<!-- eggie:end -->` holding only *Running it*, *Talking to
     the owner*, *Working on changes* and *Keeping this file current*. The markers let the
     block be replaced later without touching the owner's text. If a `CLAUDE.md` with content
     exists and no `AGENTS.md`, treat `CLAUDE.md` as the source and create `AGENTS.md` with
     `@CLAUDE.md` instead.
   - a `CONTRIBUTING.md` says how tests and migrations run → point at it from *Conventions*
     rather than copying it.
5. Commit, if the repository is git: "Eggie: project notes and rules".

## Keep it small

Both agents load `AGENTS.md` whole at the start of every session, before the owner's request.
Every line is paid for in every session, and in a long file the rules that matter get skipped.

A page the next session reads in a minute: under 120 lines. Framework documentation is not
repeated; what is specific to this project is. If a section grows past ten lines, the extra
belongs in a file under `docs/` with a one-line pointer here.

Later sessions read the file, not this skill. The template's *Keeping this file current*
section is what carries these limits into the project: it goes into every `AGENTS.md` this
skill writes, word for word.

## A file that has grown

Past 200 lines the file is trimmed before any other work, in one commit of its own
("Project rules trimmed"):

1. **Delete** what a session does not need before touching the code: what was built or fixed
   and when (git has it), the state of plans and tasks (`docs/plans/`), lists of files, routes,
   tables or settings the code already shows, text repeated from `docs/brief.md`,
   `docs/stack.md`, a recipe or a framework's documentation, and anything said twice.
2. **Move** what is still needed but long (a deploy procedure, the quirks of an outside
   service) to a file under `docs/`, and leave one line pointing at it.
3. **Keep** every rule: a gotcha, a command or a decision stays, in a line or two.
4. Replace the *Keeping this file current* section with the template's.
5. Text that was in an imported project before Eggie (everything outside the `eggie` markers)
   is not ours to cut. Leave it, and tell the owner once, in plain words, if it is long.

Then say in one sentence that the project's notes were tidied, and carry on with what the
owner asked for.

## Common mistakes

- Leaving template hints (`<!-- … -->`) or the `…` placeholders in the written file.
- Restating the framework's docs ("Django uses `manage.py`") instead of this project's habits
  ("migrations are committed; make them with `docker compose run --rm web python manage.py makemigrations`").
- Overwriting an existing `AGENTS.md`, `CLAUDE.md` or `CONTRIBUTING.md`. The owner's or the
  previous developer's text stays; ours goes in the marked block.
- Writing the brief for an imported project without saying it back to the owner first.
- Writing rules and then not following them in the same session.
- Using the file as a diary: what was built, fixed or decided today. Rules go here; history
  is in git.
