# <Project name>

<!-- Fill every section from docs/brief.md and docs/stack.md. Remove a section that does not
apply rather than leaving it empty. Delete these comments. A page, not a manual: the finished
file stays under 120 lines. -->

## What this is
<!-- Two sentences: what it does and for whom. Point at the brief and the stack record;
do not repeat them. -->
… See `docs/brief.md` for what the owner asked for and `docs/stack.md` for why it is built
the way it is.

## Running it
- `eggie up` starts it and prints the URL. `eggie status` shows what is running,
  `eggie logs` shows why something is not.
- Never `docker compose up` directly: the project gets no URL that way.
- Language tools run inside the containers: `docker compose run --rm <service> <command>`.
  Nothing is installed on the VM.
- `.eggie/overlay.yml` is generated; never edit it. `.eggie/project.yml` is ours.
- Public, live, production: the owner pushes it to a cloud kitchen with **Push to Kitchen** in
  the Eggie app; no other hosting unless they ask. Secret values stay behind and are entered
  on the kitchen. A new push replaces the kitchen's files and data, so once it holds real data,
  change it on the kitchen.

## Layout
<!-- Five lines at most: where pages, data models, styles and tests live. Folders, not a
list of files. A folder with rules of its own: "`src/payments/` — … Rules: `src/payments/AGENTS.md`". -->
A folder that names an `AGENTS.md` of its own here: read that file before changing anything
in the folder.

## Conventions of this stack
<!-- Ten lines at most. Only what is not obvious from the framework's own docs: how
migrations are made and committed, where a new page goes, the formatter if the framework ships
one, how an admin user is created. The exact commands this project uses, not the whole recipe. -->

## Testing
A test must be able to fail for a reason that matters. If you cannot name the bug it would
catch, do not write it.
- Do not write tests that only prove a function exists, that the framework works, or that a
  type accepts a value. Do not write tests to raise coverage.
- Do write tests for logic with branches and edge cases: dates and boundaries, prices and
  totals, parsing, permissions, mapping data into what a screen shows.
- Test through the public surface (a URL, a form, a function the rest of the code calls),
  not private internals, so a refactor that keeps behaviour keeps the tests.
- When unsure, do not write the test, and say what was left untested.

## Comments
Only for edge cases, workarounds and logic that is not obvious from the code. Two specific
lines beat a paragraph. Never restate what the code says.

## Talking to the owner
- At the level `~/.eggie/owner.md` names (no file or level: `just-results`): below
  `developer`, plain words and no technical questions — decide yourself and say what you decided.
- One question per message when something only they can answer.
- Always give the URL. Before saying something works, open it:
  `curl -s -o /dev/null -w '%{http_code}\n' <url>`.
- Say plainly when something failed or was skipped.

## Git
Commit after each working step, with a message that says what changed for the owner
("Menu page shows photos", not "update templates"). Never commit `.env`, uploads or
generated folders.
Outside credentials (Stripe, OpenAI, mail) are Eggie secrets: `eggie secret request NAME
"where to get it"`, and the owner fills it on the project's Secrets page. Never write a secret
value into a file or a commit. Eggie's own instructions and `eggie-pages` have the rest.

## Working on changes
Size it first. Small (fits in one sentence, a few files): confirm in one message, do it,
check it, commit. Feature (a new capability, a new screen flow, many files, or you cannot say
the result in one sentence): write `docs/specs/<date>-<slug>.md`, then `docs/plans/<date>-<slug>.md`,
then work the plan step by step. When in doubt, the larger size.

## Keeping this file current
Every session reads this file whole before it starts, so it stays under 120 lines
(`wc -l AGENTS.md`).
- It holds what a session must know before touching the code. Learned something non-obvious
  about this project (a gotcha, a command, a decision)? Add it in a line or two, in the
  section it belongs to, and replace the line it makes out of date.
- It does not hold what was built or fixed and when (git has that), the state of a plan or
  what is still open (`docs/`), lists of files, routes, tables or settings the code already
  shows, or text repeated from `docs/` or a framework's documentation.
- What matters only inside one folder (a module, a layer, an outside service) goes in a short
  `AGENTS.md` in that folder, 60 lines at most, and that folder's line under *Layout* names it.
- A section past ten lines, or no room left: move the detail to the folder it is about, or to
  a file under `docs/`, and leave a one-line pointer here. Make room before adding.
- A changed stack decision goes into `docs/stack.md`, with the reason.
