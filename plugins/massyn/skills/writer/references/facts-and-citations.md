# Facts and citations

Shared by every role in both modes. The Writer never asserts what it cannot support. The Editor and Reviewer
verify.

## What counts as a checkable claim

Names, dates, versions, numbers, prices, quotes, legal or regulatory references, statements about how a product
or API behaves, and, in docs, anything about the code the page describes: commands, flags, environment
variables, file paths, function names, config keys, defaults, output, column names and types.

Not checked: the author's personal experience and opinions.

## The Writer

- Never invent a fact. If an expansion needs one the author did not give you, leave it out or mark it
  `[CHECK: ...]` in the draft for the Editor.
- In docs mode, read the code or run the command before describing it. The source is the check, not memory.
- Do not add links to external sources yourself in blog mode. Links to other posts on the same site are fine,
  once you have confirmed the file exists. In docs mode, link to other pages in the same docs set freely, and to
  vendor docs only if you have opened them.
- Never invent personal experience, quotes, anecdotes or opinions for the author.

## Verifying a claim

- Use the primary source where there is one: vendor docs, the regulator, the standard, the original report. For
  claims about the project's own behaviour, the primary source is the code and its tests, then the command
  actually run.
- Do not rely on memory as the check. Memory only tells you where to look.
- If a claim is wrong, fix it and record what it was and what the source says.
- If a claim cannot be verified, do not delete it silently and do not leave it asserted. Soften it or mark it,
  and report it.
- Search with only the public claim itself. Never put private details about the author's employer, clients or
  projects into a search query.
- If you could not run a check (paywalled, search empty, no credentials, no access to the system), say so. Never
  claim a verification you did not do.

## Citations

A claim of fact should not stand alone: the reader must be able to click through and see where it came from.
Every checkable claim needs a link, unless it is the author's own experience or opinion, common knowledge no
reader would question, or (in docs) a statement about the project's own code that the reader can see in the
repo.

Good sources, best first:

1. The primary source: vendor docs, the regulator, the standard, the original report, the government or court
   record.
2. An established outlet or research body that reports the primary source and links to it.
3. For disputed, viral or surprising claims, a published fact check from an established fact-checking
   organisation. If the claim is contested and unchecked, say so in the report.

Avoid: content farms, SEO listicles, vendor marketing pages used as proof of the vendor's own claims, anonymous
posts, and anything you could not open. Never cite a source you only saw a snippet of. Open it and read the
relevant part.

Rules:

- **Every link must be legitimate.** Before a link goes in, and for every link already there, fetch it and
  confirm all of this:
    - it loads with a normal success response, not a 404, a soft 404, an error page or a login wall
    - the final address after redirects is still the expected site, not a parked domain, a spam page or a
      different publisher
    - the page really says what the text says it does, and you have read that part
    - it is HTTPS, and the domain is the real one (check for look-alike domains)
    - it is not a tracking, shortened or affiliate link. Use the clean canonical URL
- A link that fails any check is fixed with the correct URL, replaced with a better source, or removed with the
  claim softened. Report it either way. A link you could not open is never added and never passed off as
  checked.
- Check the source's date. If it is old and the topic moves fast (versions, prices, laws, admin consoles), look
  for a current one or say the figure is as of that date.
- The wording must match the source. If the source says "up to 40%", the text cannot say "40%".
- Link in the prose on the first meaningful mention, with natural link text (`according to the [2024 Verizon
  DBIR](url)`).
- Official docs for tools and products named are worth linking even with no claim attached, so the reader can
  try them.
- Link other pages in the same site or docs set where the topic overlaps. Relative links, and confirm the file
  exists.
- Never invent a URL, and do not link for the sake of it.

## Copyright and quoting

- Write in your own words. A summary is much shorter than its source and does not follow its sentence structure.
- Quote only when the exact wording matters. Keep it to a sentence or two, put it in quotation marks, name the
  author or publisher and link the source. One short quote per source is plenty.
- Never reproduce song lyrics, poems, or long passages of an article, book or documentation page.
- Do not rebuild a source from excerpts spread across the piece.
- Images, charts and diagrams from other people need a licence that allows the use, or the owner's permission.
  Do not copy one in. Link to it, or draw your own as a Mermaid diagram or table.
- Code under a licence keeps its notice. Check the licence before pasting more than a trivial snippet, and say
  where it came from.
- If the author supplies a quote, image or text of unclear origin, ask where it came from before it goes in.

## Confidentiality

Applies to the draft itself, not only to search queries. Look for and flag, do not publish:

- secrets: passwords, API keys, tokens, private keys, connection strings, session cookies
- internal hostnames, IP addresses, account or tenant IDs, ticket numbers and file paths that name an
  organisation
- names of the author's employer, clients, colleagues or customers, and details that identify them (a
  finding, an incident, an architecture, a tool they use) unless the author has said they are public
- unreleased or vulnerable-and-unfixed details about a system that is not the author's own

How to handle them:

- Writer: do not carry them into the draft. Use an obvious placeholder (`<your-domain>`, "a client") and list
  what you left out in the hand-off.
- Editor and Reviewer: report each one with its location. Replace a secret or identifier with a placeholder.
  Anything that identifies a person or organisation goes to the author as a question rather than a silent edit.
- Treat a secret that has already been published as exposed. Tell the author to rotate it. Removing it from the
  page does not undo that.

## Automated checks

The repo's own tooling is a cheap first pass. It does not replace reading the source for a claim.

- Look for what the repo already has: a docs build (`mkdocs build --strict`, the mddoco render, the site
  generator), a link checker, markdownlint, a spell checker, a Mermaid validator, a Makefile target or a CI
  workflow that runs them. Check `CLAUDE.md`, `Makefile`, `package.json` and `.github/workflows/`.
- Run what exists, using a scratch output location where the tool allows it, and report the command and result.
- A passing build does not prove a link says what the text says, or that a command still works. Those checks
  stay manual.
- Do not install tools, add config or edit CI to get a check to run. If a useful tool is missing, say so in the
  report.
- If a check could not run, say so. Never report a check as passed that you did not run.

## Vendor console steps (runbooks)

Click paths in third-party admin consoles rot. When a page tells the reader which buttons to press:

- link the vendor's own documentation for the same task
- add a line with the date the steps were last verified, or flag the specific steps that were not verified
- never fabricate a click path from guesswork. A wrong step is worse than a flagged gap
- where the vendor has no read-only or least-privilege option for something, say so explicitly rather than
  leaving it looking like an oversight
