---
name: eggie-rules
description: Use when a project in ~/projects has no AGENTS.md or CLAUDE.md, when an imported repository is about to be worked on for the first time, or right after the stack of a new project has been chosen — before the first line of code is written or changed in it. Also use when the owner asks to "set up rules" or "document the project", when two sessions have visibly worked differently on the same project, or when its AGENTS.md is larger than 24 KB.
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
| `<folder>/AGENTS.md` | what holds only inside that part of the project | this skill, and any session that learns it |
| `CLAUDE.md` | `@AGENTS.md` | this skill |
| `docs/brief.md` | what the owner asked for | `eggie-brainstorm`, or this skill when reconstructing |
| `docs/stack.md` | what it is built with and why | `eggie-stack`, or this skill when detecting |
| `docs/audit.md` | what shape the project is in, and what was checked | `eggie-audit` |
| `docs/specs/`, `docs/plans/` | one file per change | `eggie-brainstorm`, `eggie-plan` |

## Which path

**Neither `AGENTS.md` nor `CLAUDE.md` has a *Keeping this file current* section** (Eggie has
not written the rules yet) → *Existing project* below if the project already has code,
otherwise *New project*.
**`AGENTS.md` is larger than 24 KB** (`wc -c AGENTS.md`; in a file with `eggie` markers,
only what is between them) → *A file that has grown* below.
**Neither** → the rules are in place. Add only what is missing (the owner asked, or two
sessions worked differently) and carry on with what the owner asked for.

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
     `<!-- eggie:begin -->` and `<!-- eggie:end -->` holding only *Running it*, *Layout* (the
     template's sentence; a line is added for each folder that gets rules of its own),
     *Talking to the owner*, *Working on changes* and *Keeping this file current*. The markers
     let the block be replaced later without touching the owner's text.
     - The owner's text is not ours to cut and is not counted. In the block, *Keeping this
       file current* therefore starts: "What Eggie's sessions learn goes between the `eggie`
       markers; the text outside them is the owner's." The block's size is
       `sed -n '/^<!-- eggie:begin/,/^<!-- eggie:end/p' AGENTS.md | wc -c`.
     - Their text alone is larger than 24 KB → say so once, now, in plain words (Codex will
       not read the end of it), and shorten it only if they agree.
     - A `CLAUDE.md` with content and no `AGENTS.md` → `CLAUDE.md` is the source: the block
       goes into it and `AGENTS.md` is created holding `@CLAUDE.md`.
   - a `CONTRIBUTING.md` says how tests and migrations run → point at it from *Conventions*
     rather than copying it.
5. Commit, if the repository is git: "Eggie: project notes and rules".

## Rules at more than one level

The root file is for what holds everywhere. What matters only inside one part of the project
(a module of its own, a layer such as the data models or the drawing code, an outside
service) goes in a short `AGENTS.md` in that part's folder. A session changing the menu page
then does not read the rules of the payment module, and the one changing payments finds them
where it works.

- Write one when a part has rules of its own: a few conventions, or the first gotcha that
  only bites inside it. A folder with nothing special gets none.
- It holds the same kind of thing as the root file (conventions, gotchas, commands), about
  that folder only, and nothing the root file already says. The same things stay out of it.
- Name it on that folder's line in the root file's *Layout* section (in an imported project
  that kept its own `AGENTS.md`, the *Layout* inside the `eggie` block). Agents differ in
  what they pick up by themselves (Codex reads only from the project root down to the folder
  it was started in), so that line and the sentence under *Layout* are what make every agent
  open it.
- A new project starts with the root file alone. In an imported one, write these only for the
  parts whose habits you found while exploring.

## What belongs, not how long

Both agents load `AGENTS.md` whole at the start of every session, before the owner's request.
Every line is paid for in every session, and among history and lists the rules that matter
get skipped.

There is no fixed length. A small site fits a page; a big project with many parts may need a
few hundred lines, and that is fine while each line is something a session must know before
touching the code. Judge the content: framework documentation and Eggie's own instructions
(how a project is run, the owner's level, secrets) are not repeated; what is specific to
this project is. A section that has become a manual belongs in a file under `docs/` with a
one-line pointer here.

The one hard limit is Codex's: it stops reading instructions at 32 KiB, so the end of a
longer file is never seen. 24 KB leaves room for Eggie's own instructions.

Later sessions read the file, not this skill. The template's *Keeping this file current*
section is what carries these rules into the project: it goes into every `AGENTS.md` this
skill writes, word for word (an imported project's block changes only its first sentence,
see *Existing project*).

## A file that has grown

Past 24 KB the file is trimmed before any other work, in one commit of its own ("Project
rules trimmed"). The aim is a file of rules, not a number: stop when that is what is left.

1. **Delete** what a session does not need before touching the code: what was built or fixed
   and when (git has it), the state of plans and tasks (`docs/plans/`), lists of files, routes,
   tables or settings the code already shows, text repeated from `docs/brief.md`,
   `docs/stack.md`, a recipe, Eggie's own instructions or a framework's documentation, and
   anything said twice.
2. **Move** what concerns one part of the project to an `AGENTS.md` in that part's folder
   (*Rules at more than one level*), and what is still needed but long (a deploy procedure,
   a list of what is still open) to a file under `docs/`. Leave one line pointing at each.
3. **Keep** every rule: a gotcha, a command or a decision stays, in a line or two.
4. Replace the *Keeping this file current* section with the template's (in an `eggie` block:
   the block's form of it, and add *Layout* if the block has none).
5. Text that was in an imported project before Eggie (everything outside the `eggie` markers)
   is not ours to cut and is not counted. Leave it. A block another tool keeps between its
   own markers (Next.js writes one) stays as it is.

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
- Putting a module's rules in the root file. They go in that module's folder, with one line
  in *Layout* pointing at them.
