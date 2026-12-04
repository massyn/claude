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
- Do not add links yourself in blog mode. In docs mode, link to other pages in the same docs set freely, and to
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

## Vendor console steps (runbooks)

Click paths in third-party admin consoles rot. When a page tells the reader which buttons to press:

- link the vendor's own documentation for the same task
- add a line with the date the steps were last verified, or flag the specific steps that were not verified
- never fabricate a click path from guesswork. A wrong step is worse than a flagged gap
- where the vendor has no read-only or least-privilege option for something, say so explicitly rather than
  leaving it looking like an oversight
