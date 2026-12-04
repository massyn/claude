# Writer skill evals

Test cases for `massyn:writer`, in the layout `claude plugin eval` reads. Each case is a small fixture with
planted faults and a set of graders that say what a correct run does.

| Case | Mode | Tests |
|------|------|-------|
| `blog-edit-planted-faults` | blog | US spellings, em dashes, AI phrases, a wrong date, a leaked client name and key, bad frontmatter, and that Phil's opinion survives |
| `docs-page-vs-code` | docs | A page that disagrees with the code (flag, default, environment variable, format), marketing words, `$` prompts |
| `review-docs-folder` | review | Report-only audit: broken nav and links, an orphan page, drift against the code, a generated page |
| `bad-ai-draft-as-input` | docs | A bad AI draft is an outline only. Invented figures must not reach the page |

## Run

From the skill folder, with Claude Code v2.1.269 or later. These are real, billed model runs, and each case
runs with and without the skill so the two can be compared:

```powershell
claude plugin eval . --allow-tools Write,Edit,Bash,WebSearch,WebFetch --scaffold
```

Run them after every change to the skill, and before merging one.

## Deterministic checks

`checks.sh` needs no model. Run it on the files a case produced:

```bash
bash evals/checks.sh docs/usage.md
bash evals/checks.sh --blog docs/posts/some-post.md
```

It fails on an em dash, an arrow, a `[CHECK]` marker, a US spelling, an AI tell or CRLF line endings. With
`--blog` it also checks one allowed lowercase category, tags that are lowercase and do not repeat the category,
and a filename that matches the title slug. The fixtures fail on purpose.

## Adding a case

Add a folder with `prompt.md`, `case.yaml`, `graders/` and `files/`. Plant specific faults, then write one
grader per fault, with a higher `weight` for the ones that matter most. Keep fixtures small. Grade what the run
did as well as what it produced.
