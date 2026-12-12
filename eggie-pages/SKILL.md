---
name: eggie-pages
description: Use when the owner will need something about a project again outside this chat — a QR code to open a phone app, steps to publish to the app stores or deploy, a login you created, how to reach an admin page — or when such a page in the project's .eggie/docs/ is out of date. Also use when the owner asks to "write it down", "keep this somewhere" or "make a page for it".
---

# Pages the owner keeps

Eggie shows every Markdown file in the project's `.eggie/docs/` on the project page, under
**Docs**. Write what the owner will look for next week there, not in the chat alone.

## Where

- `<project>/.eggie/docs/<name>.md`, one level only: no subfolders of pages. Not `docs/`: that
  folder is the agents' notes.
- `index.md` opens first. With more than one page, keep `index.md` as the landing page and link
  the others from it.
- Start each page with a `# Title` line; it names the page on the page row. Keep it short ("Try
  it on your phone", "Publish to the stores").

## Format

Plain Markdown: headings, lists, tables, `code`, quotes, links.

- **QR code** — a fenced block with the language `qr`; Eggie draws the text as a QR code. It
  must hold an address the phone can open, never `localhost` or this VM's own IP:

  ````
  ```qr
  exp://abc123-anonymous-8081.exp.direct
  ```
  ````

- **Secret field** — a fenced block with the language `secret` and a `name:` line; the console
  draws a field the owner pastes the value into. Values are never shown. One block per
  credential; the text around it is the label and the steps to get it:

  ````
  ```secret
  name: EXPO_TOKEN
  ```
  ````

  For a key file add `file: true`; the owner uploads it (up to 64 KB). It is mounted read-only in
  every service at `/run/secrets/NAME`, and the env var `NAME` holds that path. `name` uses letters, digits and `_`, not starting with a
  digit, and not `PATH`, `HOME` or starting `COMPOSE_`, `DOCKER_`, `LD_`, `BUILDX_`, `BUILDKIT_`;
  a bad block shows as plain code. Without a page, `eggie secret request NAME "hint" --file` asks
  for a file on the Secrets page.

  Secrets reach a container only when it starts. After the owner saves, run `eggie secret list`
  before using it; if it says "Run `eggie up` to apply the changes.", run `eggie up` and tell the
  owner the project restarts (pages have no restart button). Pages travel with the project to a
  cloud kitchen, values do not: the owner enters them again there, usually live keys instead of
  test ones, so say on the page which kind to get. Use secrets with
  `docker compose exec <service> ...`, never `docker compose run`: it skips Eggie's overlay, so
  no secrets or mounts. `$NAME` is empty in your own shell, so expand it inside the container:
  `docker compose exec <service> sh -c 'EXPO_ASC_API_KEY_PATH="$ASC_API_KEY" eas …'`.

- **Images** — a file in the project, linked by a path relative to the page: `![Home screen](home.png)`
  next to it, `![Logo](../../public/logo.png)` elsewhere. Images from other websites are not shown.
- **Links** — another page: `[Publish to the stores](stores.md)`. A website: a full `https://`
  address; it opens in the owner's browser.
- **Buttons** — a fenced block with the language `action` and one action id. Eggie shows a card
  with what the action does, its exact command and a **Run** (or **Start**/**Stop**) button:

  ````
  ```action
  ios-build
  ```
  ````

  Run `eggie actions` in the project folder (or with `--project <id>`) and use only the ids it
  lists; never invent one. It prints `id  type  name`, plus `(uses expo, apple)` for an action that
  needs sign-ins: tell the owner the card will ask them to connect or sign in to those, and take the
  rest of what it asks from the recipe's own instructions, not a guess. An id you need is not
  listed: the recipe is not added yet, so run `eggie recipe add <slug>`; if no recipe has it,
  tell the owner there is no such action. An id Eggie does not know
  shows an error card with no button. The card itself carries the sign-ins the action lists: a
  **Connect** button (Expo opens a sign-in link in the owner's browser) and, while it runs,
  fields for Apple's questions (Apple ID, password, a code from their phone), so never write
  those steps out. Put the block where the step belongs, then tell the owner to press it and
  what it may ask for; Apple asks only when it needs to, so a second build often asks nothing. They sign in
  themselves, so never write a command for them to paste instead, and do not run the action's
  command for them: if they ask, explain the button is the way because it needs their own
  sign-in. You cannot define actions; they come only from Eggie recipes (`eggie recipe add`).
- **No HTML.** It is shown as text, not run.

## What goes on a page

- Only what the owner acts on: what to open, what to tap, where to sign in, what to do next.
  Write at the owner's level from `~/.eggie/owner.md`.
- Never a password or a secret value: pages are committed and travel with the project. Write the
  user name and where to sign in; give the password in the chat and ask them to save it. Keys
  for outside services go in a `secret` block or on the **Secrets** page.
- When a fact on a page changes (a new address, a step done), update the page in the same
  change. Delete a page that no longer applies.

Then tell the owner in one sentence that it is under **Docs** on the project's page in Eggie.
