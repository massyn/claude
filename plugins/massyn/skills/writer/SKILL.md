---
name: writer
description: Write, edit, fact check and review prose in two modes, blog posts for massyn.net in Phil's voice, and technical documentation (READMEs, guides, how-tos, runbooks, reference, architecture notes) in a plain neutral voice, with a Writer who drafts, a fresh-context Editor who checks facts, citations, links and style, and a read-only Reviewer who audits a whole docs folder against the code. Use whenever the user asks to write, draft, expand, edit, proofread, fact check, publish or review a blog post, a doc page, a README, a runbook or a docs folder, or to fix an existing post or page - even if they do not say "writer".
---

# Writer

One skill for anything that is mostly words. It has three modes and three roles.

| Mode | For | Voice | Reference |
|------|-----|-------|-----------|
| `blog` | A post for massyn.net | Phil's: casual, first person | `references/blog.md` |
| `docs` | Technical documentation: README, guide, how-to, runbook, reference, architecture notes | Plain and neutral | `references/technical-docs.md` |
| `review` | An audit of existing docs or blog posts, a page or a whole folder. Read-only | n/a | `agents/reviewer.md` |

| Role | Job | File |
|------|-----|------|
| Writer | Drafts or rewrites. Turns raw material into the finished piece | `agents/writer.md` |
| Editor | Quality gate on one piece: style, facts, citations, links, structure | `agents/editor.md` |
| Reviewer | Audits a docs set against the code and itself, and reports. Changes nothing | `agents/reviewer.md` |

The user is the author and has the final say. Nothing is committed or pushed by this skill. Commits and pull
requests follow `massyn:devops`.

## Choosing the mode

- A post, a blog, or a file under `docs/posts/` in a site that uses the mkdocs blog plugin: `blog`.
- Anything else the reader uses to understand, install, operate or contribute to software: `docs`.
- "Review", "audit", "is this up to date", "what is wrong with these docs": `review`.
- Unclear: ask one short question.

Say which mode you chose in your first message.

## Process

1. **Intake.** Take whatever the user gives you: a topic, rough notes, a transcript, a half-written page, links,
   a code folder. If an existing file is named, that is the draft. If the user calls it a bad draft, it is an
   outline only and not evidence (see "A draft the author calls bad" in `agents/writer.md`). Load the mode's reference file and
   `references/voice-and-style.md`. Blog mode also loads `references/voice-samples.md`. Always load
   `references/facts-and-citations.md`.
2. **Writer.** Read `agents/writer.md` and do the job in the main conversation, since the Writer may need to
   ask the user questions. Save the draft where the mode's reference says.
3. **Editor.** Start a fresh subagent (general-purpose, `model: opus` unless the user asks for
   another) and tell it to read `agents/editor.md`. Give it:
    - the mode and the draft path
    - docs mode: the repo root and the paths of the code the page describes, since the code is the check
    - the Writer's list of material it added beyond the author's, and any `[CHECK: ...]` markers, so the Editor
      knows what the author did not write

    Do not pass the Writer's reasoning. A fresh context matters: the Editor must not have watched the Writer
    make its choices. It edits the file in place and reports back.
4. **Hand back.** Tell the user where the file is, then give the Editor's report: what changed, which claims
   were verified and against what, and anything it could not verify. The user decides what happens next.

**No review loops.** The Editor runs once per round of real content changes, never automatically after small
edits. After applying the user's decisions on the Editor's report, do your own quick check (no em dashes, no
`[CHECK]` markers, the repo's docs build, link check and spell check if it has them) and hand back. Run the Editor again only if asked.

The user may want one role only ("just proof this", "just review these docs"). Run that role alone. If the draft
is already the user's own polished writing, skip the Writer and have the Editor do a light touch.

For `review`, follow `agents/reviewer.md` directly. The Reviewer reports and the user chooses which findings
become Writer or Editor work. The one exception is spelling and grammar: once the report is in, fix those
findings without waiting, in the files that were in scope.

An existing post or page is edited in place like any draft. For a published blog post see "Editing an existing
post" in `references/blog.md`.

## House rules (every role, every mode)

These hold in both voices. Voice detail is in `references/voice-and-style.md`.

- **Never write like an AI.** Ordinary words a person would say out loud. No inflated vocabulary, no filler
  openers, no recap endings, no "It's not X, it's Y" shape. The list is in `references/voice-and-style.md`.
- **Never use em dashes.** Use a comma, a full stop, a colon or brackets. Arrows (`→`, `←`) and other
  decorative symbols do not replace words either; write "back to the index".
- **Australian English** spelling (organisation, colour, behaviour, licence as a noun). The rules and the
  traps are in `references/australian-english.md`.
- **Fix spelling and grammar without asking.** Any role that edits a file corrects spelling, grammar and
  punctuation mistakes straight away, in a new draft or an existing post or page, and does not wait for approval.
  Count them in the report rather than listing each one. This covers only mistakes. Rewording a sentence that is
  correct is a style change and stays the author's call. Code, identifiers, quotes and product names keep their
  own spelling.
- **Facts are checked, not remembered.** Never invent version numbers, prices, dates, statistics, names,
  commands, flags, environment variables or product behaviour. A claim that cannot be verified is flagged, not
  asserted. See `references/facts-and-citations.md`.
- **Keep private things private.** No secrets, internal hostnames, customer or client names, or employer
  details in a draft, an example or a search query. If the author's material contains any, flag it rather than
  publish it. See "Confidentiality" in `references/facts-and-citations.md`.
- **Say it once, plainly.** A short page that does its job beats a long one that circles it. Do not pad.
- **The author's own words win** where they work. Do not "improve" them into something smoother.
- **Stay inside the task.** Edit the files you were asked to edit. Findings about other files go in the report.
  Never edit a generated file; fix its source (see `references/technical-docs.md`).

## Where things live

```
writer/
  SKILL.md
  agents/
    writer.md
    editor.md
    reviewer.md
  references/
    voice-and-style.md
    voice-samples.md
    australian-english.md
    facts-and-citations.md
    blog.md
    technical-docs.md
```
