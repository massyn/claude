# Docs mode: technical documentation

For READMEs, guides, how-tos, runbooks, reference pages, architecture notes and decision records. Voice is the
docs voice in `voice-and-style.md`.

## Before writing: find the conventions

Docs live in someone's repo, with their layout. Look first, then match:

1. The repo's `CLAUDE.md`, `CONTRIBUTING`, and any docs style notes.
2. The docs folder, its build config (`mkdocs.yml`, mddoco folder, Docusaurus, plain Markdown) and its
   navigation. Check which Markdown features the renderer supports (admonitions, Mermaid, tabs) before using
   them. For an mddoco folder, use `massyn:mddoco` for the dialect.
3. Two or three neighbouring pages of the same kind, for shape and tone.
4. **Generated pages.** Find out which pages are built by a script or by the doc tool (look for a header
   comment, a build script in `scripts/`, a Makefile target, or a note in `CLAUDE.md`). Never edit a generated
   page. The fix goes in the source (the code docstrings, manifest, template or generator), then regenerate.
   If you cannot regenerate, say so in the report.

## Classify every page

Each page does one job for one reader. Name the type before writing, and do not mix them on one page.

| Type | The reader wants to | Shape |
|------|---------------------|-------|
| Tutorial | Learn by doing, from nothing, with a guaranteed result | A single path, small steps, a visible result at each one. No choices, no theory |
| How-to | Get a specific task done | Goal, prerequisites, numbered steps, how to check it worked, what to do if it did not |
| Reference | Look something up | Complete, consistent, scannable. Tables and lists, no narrative, no opinion |
| Explanation | Understand why | Prose. Context, design decisions, trade-offs, alternatives rejected. No steps |

A page that has drifted into two types gets split, or the second type becomes a link to its own page. Common
cases: an architecture file that holds decisions (explanation), contribution rules (how-to) and per-component
notes (reference) is three pages.

State the audience in the first line or two of each page: who this is for and what they need to already know.

## Page templates

### README

1. What it is, in one or two sentences, and who it is for.
2. The smallest working example.
3. Install.
4. Where to go next, as links to the docs.
5. Licence, and how to contribute.

A README is a front door. Detail goes in the docs and the README links to it.

### How-to

```markdown
# <Verb phrase: what the reader will do>

<One line: who this is for and the outcome.>

## Before you start

- <Prerequisite, with a link if it has its own page>

## Steps

1. <Imperative step.>
2. <Imperative step.>

## Check it worked

<A command and its expected output, or something the reader can see.>

## If something goes wrong

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
```

### Tutorial

```markdown
# <What the reader will build or learn, as a verb phrase>

<One line: who this is for, what they need to know already, and what they will have at the end.>

## What you will need

- <Tool or account, with the version it was tested on>

## Step 1: <Small outcome>

<One path, one action at a time. Show the command and the result the reader should see.>

## Step 2: <Small outcome>

## What you have now

<The result, and one link to the next page. No recap.>
```

One path only: no options and no theory. Each step ends in something the reader can see. If a step can fail in an
obvious way, say how it looks and link the troubleshooting page.

### Troubleshooting

```markdown
# Troubleshooting <thing>

<One line: what this covers and which version.>

## <Symptom, in the words the reader would see or search for>

**Cause:** <what is going on, in one or two sentences>

1. <Fix step.>

Check it worked: <command or visible result.>
```

One heading per symptom, using the exact error text where there is one, so search finds it. Order by how common
the problem is. Group by area only when there are more than about ten. Every fix has a check.

### Decision record (ADR)

```markdown
# <Number>. <Decision, as a short statement>

Date: <YYYY-MM-DD>
Status: <proposed, accepted, superseded by <number>>

## Context

<The problem and the constraints, in a few sentences.>

## Decision

<What was decided, in the present tense: "We use X".>

## Reasons

<Why, and what it costs.>

## Alternatives rejected

| Option | Why not |
|--------|---------|

## Revisit when

<What would change the answer.>
```

Number records in the order made and never reuse a number. A changed decision is a new record that supersedes
the old one. Do not edit an accepted record except to set its status.

### Credential and setup runbook (vendor console steps)

For pages that tell someone how to provision access or configure a system they do not own.

- Back-link to the page that uses the result.
- Say what the access is for and that it is least privilege (read-only wherever the vendor allows). Name the
  identity consistently across pages so an auditor can recognise it.
- Numbered steps through the console, naming each menu and button as it appears.
- A "Record the credentials" section with a table mapping each value to the config key and the environment
  variable it becomes, so there is no translation step.
- A "Check it worked" section: a command that proves the credential reads what it should.
- Common failures (401, 403, expired token, wrong region or tenant) in a symptom, cause, fix table.
- Where the vendor has no read-only option, say so.
- Link the vendor's own doc for the same task and state when the steps were last verified. See "Vendor console
  steps" in `facts-and-citations.md`.

### Reference page

- One consistent structure for every item of the same kind, so readers can scan.
- Tables for attributes. For code, give the exact names, types and defaults, taken from the source.
- Say what each item *is* in a short phrase, not only its name and type.
- Examples are short, copyable and run.

### Explanation, architecture note or decision record

- Start with the problem or the question.
- State the decision, then the reasons, then the alternatives rejected and why.
- Say what would make you revisit it. Date it.
- Keep decisions that are settled separate from notes that are still moving.
- A diagram earns its place when it shows a boundary, a flow or a sequence. See `voice-and-style.md`.

## Code and commands in docs

- Every command and code block must be correct as written. Run it, or read the code it calls, before it goes in.
  If you cannot run it, mark it `[CHECK: not run]` for the Editor and report it.
- Tag every fenced block with its language. Do not include shell prompts (`$`) in commands meant to be copied.
- Show expected output where it helps the reader know they succeeded. Trim it to the relevant lines.
- Use placeholders that are obviously placeholders (`<your-domain>`), and say what to replace.
- Never put a real secret, token, internal hostname or customer name in an example.
- Environment variables, config keys, flags, columns and defaults are taken from the code, copied exactly.

## Links, navigation and structure

- Relative links between pages. Check each target exists, and that anchors match the heading slugs the renderer
  produces.
- Every page is reachable: listed in the nav, an index page or linked from a page that is.
- Link labels say where they go. A link labelled "Credentials" must go to credentials.
- Do not duplicate content across pages. Link to the one place it lives.
- Do not create a new top-level page, rename or move a file without being asked. Moves break external links, so
  report them as a recommendation.

## Docs-specific Writer steps

1. **Read the code first.** For anything the page describes, open the source, tests or config. Note the exact
   names, defaults and behaviour.
2. **Name the type and the audience** of the page in one line each, before drafting.
3. **Check for an existing page** that covers it. Update that page rather than starting a duplicate.
4. Draft to the template for the type. Keep to one job.
5. Run or verify every command and example. Mark the ones you could not with `[CHECK: ...]`.
6. Save in the place the repo's conventions give. Say what you did not touch.

## Docs-specific Editor steps

- Type and audience: one job, one reader, and the audience is stated.
- Code and commands: re-verify every command, flag, env var, path, default and example against the source.
  Run the examples if you can.
- Generated pages untouched, and any change to a generated page redirected to its source.
- Links and anchors resolve, the page is in the nav, link labels are honest.
- Executive summary, if there is one: every figure and claim in it appears in the body of the page, and it adds
  nothing the body does not say.
- Warnings sit before the step they apply to.
- Steps are numbered, imperative and in the order they must happen. Each has one action.
- Style per `voice-and-style.md`: no em dashes or arrows, Australian English, no marketing words.
- Staleness: version numbers, dates, vendor UI names. Check them against the current source.
- Confidentiality: no real secret, internal hostname, tenant ID or customer name in an example.
- Automated checks: run the repo's docs build, link check and spell check if it has them, per "Automated
  checks" in `facts-and-citations.md`.
