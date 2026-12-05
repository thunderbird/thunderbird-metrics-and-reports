---
layout: base
title: "How to run a Codex adversarial audit"
---

# How to run a Codex adversarial audit

This folder holds code audits of this repository by OpenAI Codex. The first one
is [2026-12-04](2026-12-04-codex-adversarial-audit.html). An adversarial audit
questions the design, the assumptions and the failure modes of the code. It
does more than look for typing errors.

The audit uses the Codex plugin for Claude Code. The plugin has two commands
for this work:

| Command | What it reviews |
|:--|:--|
| `/codex:adversarial-review` | A diff only: your uncommitted changes, or a branch against its base (`--base <ref>`). |
| `/codex:rescue` | Any task that you describe in words, for example a read-only audit of whole folders. |

On a clean `main`, `/codex:adversarial-review` finds nothing to review. To
audit the code as it is, use `/codex:rescue`.

## One-time setup

You do this once per computer. It was done on 2026-12-04.

1. In Claude Code, add the plugin marketplace and install the plugin:

   ```
   ! claude plugin marketplace add openai/codex-plugin-cc
   ! claude plugin install codex@openai-codex
   ```

2. Run `/reload-plugins`.
3. Install the Codex CLI. If you use nodenv, also run `nodenv rehash`:

   ```
   ! npm install -g @openai/codex
   ```

4. Sign in. This opens a browser login with your ChatGPT account:

   ```
   ! codex login
   ```

5. Run `/codex:setup` and make sure that it reports `ready: true`.

Leave the review gate off. The gate makes Codex review every Claude reply
before Claude can stop. The plugin warns that this can loop and use up your
usage limits quickly.

## Run an audit of the whole code

1. Make sure that `main` is current: `git pull`.
2. In Claude Code, run this command. It is the prompt of the 2026-12-04 audit:

   ```
   /codex:rescue Read-only audit, do not edit any files. Adversarially review scripts/ and .github/workflows/ in this repo: question the design, the assumptions and the failure modes under real-world conditions, and ignore the deprecated scripts listed in CLAUDE.md.
   ```

3. Codex runs as a background job. The 2026-12-04 audit took about three
   minutes. Check it with `/codex:status`, and read the report with
   `/codex:result`.

To audit only recent changes instead, use for example
`/codex:adversarial-review --base HEAD~5`. You can add focus text after the
flags, for example `--base HEAD~5 question the Quad9 check design`.

## Publish the result

1. Read the report before you publish it. If a finding describes a security
   hole that is not fixed yet, fix it first or leave it out of the page: this
   repository and its site are public.
2. Save the report as `audits/YYYY-MM-DD-codex-adversarial-audit.md`, with a
   short header and a status table on top. Use the 2026-12-04 page as the
   template.
3. Change the local file paths in the report to GitHub links that point to
   the commit that Codex reviewed, so that the line numbers stay correct.
4. Link the page from the "Code audits" section of `index.md`.
5. Run `uv run scripts/check_raw_html.py audits/*.md` and
   `uv run scripts/check_report_render.py audits/*.md`, then commit and push.
6. File an issue for each finding that you do not fix now, and link the
   issues from the status table.
