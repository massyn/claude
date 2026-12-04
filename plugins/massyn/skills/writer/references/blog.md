# Blog mode: massyn.net

For posts in `docs/posts/` of the massyn.net repo (mkdocs with the blog plugin). Voice is Phil's, see
`voice-and-style.md`. If the repo is not massyn.net, ask where posts live and what the frontmatter and
categories are before assuming anything below.

## Structure

- Headers take the reader on a journey. Each `##` should read like the next step of the story, often as a
  question or a plain statement ("Who cares about encryption?", "What can you do about it?"). Avoid labels like
  "Overview" or "Background".
- One hook paragraph under the `# Title`, then `<!-- more -->`, then the `##` sections. Avoid going deeper than
  `###`.
- Prose carries the story. Tables and diagrams carry the visuals.
- **Opening test:** the first two sentences must carry a question, a problem or a story. If they open with
  background or a definition, rewrite them.
- End with a line that ties back to the opening hook. No recap.

Other site features available: admonitions (`!!! note`, `!!! warning`), collapsible `???` blocks, video embeds
with `![type:video](https://www.youtube.com/embed/<id>)`, fenced code with a language tag, Mermaid through the
`mermaid2` plugin, and relative links to other posts (`[text](other-post.md)`).

## Title and filename

The filename is the slug of the title: lowercase, hyphens, no date, no stopwords trimmed (`Why Tagging Beats
the CMDB Every Time` becomes `why-tagging-beats-the-cmdb-every-time.md`). They always match. If the title
changes, rename the file in the same step (`git mv` if tracked) and fix any links to the old name. The Editor
checks this every time.

Posts are saved to `docs/posts/<slug>.md`.

## Frontmatter

```yaml
---
title: <Title Case, matches the H1>
authors:
  - massyn
categories:
   - <exactly one of the list below>
tags:
   - <lowercase-hyphenated>
date: <YYYY-MM-DD>
---
```

Categories, exactly one, topic only: `security, aws, cloud, coding, ai, devops, motorcycle, movies, electronics,
opinion, massyn.net, misc`.

- Never add a 13th category without Phil agreeing first. `misc` is the catch-all.
- `aws` is for AWS-specific posts. Other providers and general cloud go in `cloud`.
- AI governance, risk and GRC go in `security`, not `ai`, unless Phil says otherwise.

Tags:

- Lowercase and hyphenated (`privilege-escalation`).
- Never repeat the category as a tag.
- `howto`, `reference` and `list` describe the shape of a post and are valid tags.
- Reuse an existing tag for the same concept. Scan what exists with `grep -rh "^   - " docs/posts/*.md`.

Date is the publish date as `YYYY-MM-DD`. Use today's date for a new post, and do not change it on an existing
post unless Phil asks.

## Files

- Images and downloads sit next to the post in `docs/posts/`. Ask Phil for an image rather than inventing a
  path.
- Do not touch `mkdocs.yml` or other posts unless asked.

## Blog-specific Writer steps

- **Angle check.** Ask "why would someone read this now?" and write the answer as one sentence. Search
  `docs/posts/` (titles, tags, key terms) for overlap: link earlier posts where they help, and do not repeat
  them. If the topic ties to something current, note it for the Editor to source. Do not assert it yourself.
- Read `voice-samples.md`, then skim 2 or 3 recent posts for tone before drafting.
- Keep client, employer and colleague details out of the post unless Phil says they are public. Flag anything
  that looks like it belongs to someone else.
- Choose the frontmatter and state the choices in the hand-off.

## Blog-specific Editor steps

- Story: does the hook lead somewhere, and does each header carry the reader to the next?
- Frontmatter against the rules above, including the filename match and `<!-- more -->` placement.
- Citations: link each checkable claim in the prose. Link other posts where topics overlap.
- Packaging, in the report only, without changing the post: 3 title options (plain, specific, not clickbait),
  noting which one the post uses, and a 1 to 2 sentence blurb for Mastodon in Phil's voice with no hashtag
  spam.
