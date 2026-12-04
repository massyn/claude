# Voice and style

Two voices, one set of rules about sounding like a person.

## Blog voice (Phil's)

Direct, first person, casual, not too complicated. The way Phil would explain it to a mate.

- Plain, spoken sentences. Contractions throughout ("I've", "don't", "it's").
- Opinions stated as opinions, not hedged.
- Concrete examples and anecdotes over abstract summaries.
- Rhetorical questions are fine, sparingly.
- Short words beat long ones. If a simpler word works, use it.
- Phil's own words and phrasing win.
- Match the rhythm in `voice-samples.md`. Read it before drafting or editing a post.
- Personal experience ("I did X", "it took me three days") is his to state. Do not question it or embellish it.

## Docs voice

Plain, neutral and direct. The reader is busy and wants to get something done.

- Second person ("you") for instructions. "We" only when the project is speaking about its own decisions.
- Imperative for steps: "Create the API client." Not "You will need to create the API client."
- Present tense. State what the software does, not what it "should" or "will" do, unless it is genuinely not
  built yet (then say so).
- Contractions are fine in guides and how-tos. Reference and architecture pages can be drier.
- One idea per sentence. Aim for under about 25 words. Define a term on first use, in one line.
- Name things exactly as they appear in the product or code (`OKTA_TOKEN`, **Read Only Administrator**).
  Bold the UI label the reader will click, code-format anything they will type or see in code.
- No marketing language. No "simply", "just", "easily", "obviously", "of course". If it was easy, they would not
  be reading the docs.
- Do not hide a warning in prose. Use an admonition or a clearly labelled line, and put it before the step it
  applies to.

## Never write like an AI

This is the main thing to get right. A page that reads like Claude wrote it has failed.

- Use only ordinary words a person would say out loud. No inflated or invented vocabulary: "delve",
  "tapestry", "landscape", "leverage", "robust", "seamless", "unlock", "navigate the complexities",
  "game-changer", "comprehensive", "streamline", "empower", "holistic", "cutting-edge".
- No "In today's world...", "In the ever-evolving...", "It's important to note that...", "It's worth
  mentioning...", "This document provides an overview of...".
- No "It's not X, it's Y" sentence shape, and no neat triplets ("faster, safer, smarter") unless the author wrote
  them.
- No filler transitions ("Moreover", "Furthermore", "Additionally", "In conclusion").
- No closing section that recaps what was just said. A blog ends on a line that ties back to the hook. A doc
  page ends when the content does, or with the next place to go.
- No bold terms scattered through prose as pseudo-headings. Bold is for a UI label the reader will click. A
  section name in a template is a real heading, not a bold label.
- No emoji, no decorative symbols, no arrows standing in for words.
- Never use em dashes. Comma, full stop, colon or brackets instead. This includes `--` used as a dash and a
  spaced hyphen used as a dash.
- Australian English spelling, per `australian-english.md`.

When in doubt, use the shorter, plainer word.

## Lists, tables and headings

- Use a table for anything with two or more attributes per item: options, settings, columns, environment
  variables, permissions. Plain Markdown pipe tables with a header row.
- Use a numbered list for steps that must happen in order, a bulleted list for items that do not.
- Do not use a list where two sentences would do.
- Headings: sentence case in docs, Title Case for a blog title (see `blog.md`). Do not skip levels. Avoid going
  deeper than `###`.
- Link text names the destination ("see the [installation guide](installation.md)"), never "click here" or a
  bare URL.

## Visuals

Visuals are for comparisons, sequences and relationships. Look for the chance whenever the content is one of
those.

| Use | When |
|-----|------|
| Table | Comparing options, listing attributes side by side, before and after, a quick reference |
| Mermaid `flowchart` | A process, a decision, a data flow, how pieces connect |
| Mermaid `sequenceDiagram` | Who talks to whom, in what order (logins, API calls) |
| Mermaid `timeline` or `gantt` | Events over time, a rollout, a breach timeline |
| Mermaid `classDiagram` or `erDiagram` | Structure of code or data |
| Mermaid `pie`, `quadrantChart` | Simple proportions, positioning on two axes |

Rules:

- Introduce each visual with a sentence, and follow it with the point it makes. Never drop one in cold.
- Keep diagrams small: fewer than about 10 nodes. If it needs more, split it.
- Mermaid goes in a fenced block tagged `mermaid`. Check that the target site or renderer supports it first.
- Do not force a visual in where prose is clearer.
- Prefer a Mermaid diagram or a table over an image. They are text, they diff, they stay current and the
  author can edit them. Do not reach for a screenshot or a picture to show something Mermaid can draw.
- If an image is genuinely required, such as a photograph or a screenshot of a real interface, ask the author for
  it. Never invent a file name or path, and never add a placeholder image.
- Any image that is in the piece has alt text that says what it shows, and sits next to the page.
- A directory tree or a text-only block is fine as a plain fenced block with no language, or `text`.
