---
name: improve
description: Make the user's repos, skills and ways of working better, sustainably - consolidate CLAUDE.md rules into the right layer (shared skill, ~/.claude/MACHINE.md or project CLAUDE.md), fix spelling and grammar, upgrade stale pinned versions, check apps against the standards in the skills, and switch on Dependabot and review SonarCloud findings. Use when the user asks to improve, consolidate, tidy, audit or upgrade repos, CLAUDE.md files, skills or dependencies, asks "what should become a skill", or runs /massyn:improve.
---

# Improve - make things better, in the place that lasts

Better means more sustainable: fix the cause once, in the place every repo benefits, rather than patching
one project. An improvement must leave a user or the system measurably better off - safer, faster, more
reliable, less to maintain, or closer to a standard. Taste is not improvement.

## The layers of instruction

A rule belongs in exactly one layer: the most specific one that still covers every place it applies.

| Layer | Holds | Shared with others? |
|---|---|---|
| Plugin skills (`massyn`) | Conventions anyone could adopt: stack rules, git workflow, layout, testing | Yes - public, auto-updating |
| `~/.claude/MACHINE.md` | Personal preferences and facts about this computer: spelling, writing style, local paths, tools, personal rules | No |
| `~/.claude/CLAUDE.md` | A few lines that import `@MACHINE.md` and point at the skills | No |
| Project `CLAUDE.md` | How this one project differs: its stack choices, commands, exceptions | With the project |

**Precedence:** the project `CLAUDE.md` wins over `MACHINE.md`, which wins over a skill. A project may
override any convention; say so in the file when it does, and why.

### Classifying a rule

Ask in this order:

1. **Would it help someone who has never met this user?** (a Flask layout rule, a branch workflow, a
   testing convention) -> a skill. Skills are public: no personal names, hosts, paths, tokens or
   preferences, and nothing that only suits one person's taste.
2. **Is it a preference or fact about this user or computer?** (Australian English, no emdashes, where
   repos live, which Citadel rooms exist, forbidding AI attribution) -> `MACHINE.md`.
3. **Is it true only for one project?** -> that project's `CLAUDE.md`.

A rule found in several repos' `CLAUDE.md` files is a candidate for 1 or 2. A rule in a project file that
repeats a skill word for word is redundant: remove it. A rule that contradicts a skill is either a real
project exception (keep, and mark it as one) or drift (report it).

## What counts as an improvement

| Kind | Examples | Permission |
|---|---|---|
| **Spelling and grammar** | Obvious typos and mistakes in CLAUDE.md files, skills, READMEs, docs and comments, in Australian English (`colour`, `organise`) | **None. Just fix it** |
| **Consolidate** | A note in a project `CLAUDE.md` that should be universal: move it to the shared skill, then remove it from the project | Ask once for the move, then do both halves |
| **Keep current** | Old pinned versions: Python packages, npm packages, GitHub Actions, Docker base images, tool versions. Upgrade to the latest stable, test, remove known vulnerabilities | Ask per repo, then branch, upgrade, test and open a PR |
| **Meet the standard** | An app that claims a skill but does not follow it: a PWA with no manifest or service worker, a Flask app off the golden template, a repo missing the layout folders | Ask per repo, then fix on a branch |
| **Do what is right** | Dependabot on for every ecosystem a repo uses; open SonarCloud and security alerts reviewed and fixed | Ask per repo (settings and fixes), then act |
| **Cosmetic or taste** | Colours, spacing, naming style, wording that is not actually wrong | Never; leave it |

Changing a button's colour is a UI tweak, not an improvement. Making an app follow the PWA rules so it
is truly installable and universal is one.

### Spelling and grammar

Fix without asking, and say what you fixed in the report. Use Australian English: `colour`, `behaviour`,
`organise`, `analyse`, `centre`; a computer `program` is spelt `program`. Leave alone anything that is
not prose written for this project: code identifiers, API and CSS property names (`color`), quoted text,
third-party and generated files, and proper nouns. Keep these fixes in their own commit so the diff is
easy to review. A fix in a repo still follows that repo's workflow from the `devops` skill.

### Keep current (pinned versions)

Look at what each repo pins: `requirements*.txt`, `pyproject.toml`, `package.json` and lock files,
GitHub Actions `uses:`, `Dockerfile` bases, and tool versions in workflows. Take the latest version from
the registry or the project's releases, never from memory. For each stale pin say how far behind it is
and whether it has known vulnerabilities (`pip-audit` or `npm audit` when installed, plus the repo's
GitHub security alerts). Upgrade on a branch, read release notes for breaking changes, run the full
tests, and put it all in one pull request. Do not merge it. Fix vulnerable pins first.

### Do what is right: Dependabot and SonarCloud

- **Dependabot:** every repo needs `.github/dependabot.yml` covering each ecosystem it uses (pip, npm,
  github-actions, docker). If it is missing or incomplete, propose the file. Turning on Dependabot alerts
  or security updates in repo settings is an account setting: ask first.
- **SonarCloud:** where a repo is analysed (a `sonar-project.properties`, a workflow step or a badge),
  review the open issues and vulnerabilities and propose fixes in order of severity. Use whatever access
  is already configured (a connector, `gh`, or an API token the user has set up); if there is none, say
  so and ask. Never print a token.
- Where a repo has no static analysis and the user wants some, use the `sast` skill.

### Verify runtime assumptions

When code filters, parses or compares values from an external API or CLI tool, verify what that source
actually returns before accepting the code as correct. Do not assume the format -- check it:

- Run the actual command or API call and inspect the output.
- Compare the observed shape against what the code expects (field names, string formats, presence of
  optional fields).
- If they differ, fix the code and note the discrepancy in the report.

This applies to any comparison against a string constant (login names, status values, field keys), any
`.get()` chain on API output, and any filter that could silently match nothing.

### Meet the standard

Pick the skill an app claims (`flask`, `flask-pwa`, `flask-mcp`, `python`) and check the app against it.
The value is in rules that make an app truly conform, such as the PWA manifest, a root-scoped service
worker, 44px touch targets and safe-area handling, not in polish. Where a check keeps failing across
repos, the skill is probably unclear or the template is out of date: fix the skill, not just the app.

## Procedure

Work read-only, apart from spelling and grammar, until the user has agreed what to change.

1. **Sync** the plugin repo (`claude`) per the `devops` skill, so skills are current.
2. **Inventory.** Read every `CLAUDE.md` in the repos under the user's code directory (and any
   `.claude/CLAUDE.md`), `~/.claude/CLAUDE.md` and `~/.claude/MACHINE.md`, and the skill descriptions.
   For each repo note its stack, its pins, and its Dependabot and Sonar setup. Do not read `.env` files
   or anything secret.
3. **Fix spelling and grammar** as you read, per the section above.
4. **Find the candidates:**
   - rules repeated across repos (the same instruction in three or more places);
   - project rules that duplicate or contradict a skill;
   - rules in `~/.claude/CLAUDE.md` that are not an import or pointer, and so belong in `MACHINE.md`;
   - rules inside a skill that are personal rather than universal;
   - stale pins, missing Dependabot, open Sonar or security findings, apps that miss their standard;
   - lessons from the current session that a new session would otherwise have to rediscover.
5. **Report** (format below), then stop and wait for the user to choose items.
6. **Apply only the chosen items**, each in its own place:
   - **Skills:** in the `claude` repo, on a working branch with one pull request, following `devops`.
     Write in the skill's existing style and keep it universal.
   - **`MACHINE.md`:** edit directly; it is local to the machine.
   - **A project repo (its `CLAUDE.md`, pins, Dependabot, fixes):** only repos the user named, on that
     repo's own branch and pull request per `devops`, one pull request per repo.
7. Say what moved where, what was fixed, and what remains.

Never delete a rule from its old home until it exists in the new one. When a rule moves from a project
to a skill, the project `CLAUDE.md` loses it in the same piece of work.

## Report

One list, grouped by action, each item one line with the repos involved:

- **Fixed (spelling and grammar):** what and where, already done.
- **Move to a skill:** rule - found in repos - proposed skill and section.
- **Move to MACHINE.md:** rule - where it is now.
- **Remove (duplicates a skill):** repo - rule - the skill that already says it.
- **Drift (contradicts a skill):** repo - rule - the skill rule - exception or fix?
- **Keep current:** repo - pin - installed vs latest - known vulnerabilities.
- **Do what is right:** repo - Dependabot status - open Sonar or security findings by severity.
- **Meet the standard:** repo - skill - what fails.
- **Leave:** a one-line count of project-specific rules and cosmetic findings, with no detail.

End with "Which of these shall I apply?" and wait.

## Keeping it going

When a session settles a way of working that a fresh session would not know, offer to record it in the
right layer using the rubric above, rather than leaving it in the conversation.
