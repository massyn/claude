---
name: devops
description: Git and GitHub workflow - syncing with the remote before work starts, LF line endings, working directly on main in repos with no CI/CD, working branches and pull requests in repos with CI/CD (named after the next PyPI version for packages), staging, commits, pushes and version bumps, with hard limits on main/master in CI/CD repos and on PR approval. Use before running ANY git command that changes state (add, commit, push, merge, rebase, reset, tag, stash, checkout of files), before creating or updating a pull request, and whenever the user asks to commit, save, push, branch, release, publish, bump a version or "ship" work. Also use whenever creating or editing a GitHub Actions workflow (CI/CD, build, deploy, publish), whose actions and tool versions must be current, and whenever the user asks for repo housekeeping (failures, open PRs, security alerts, issue triage), or you spot open Dependabot alerts (upgrade by default).
---

# Git workflow

## Which workflow applies

Before the first git command that changes state, check whether the repo has CI/CD:

```bash
ls .github/workflows
```

- **CI/CD repo** - one or more files in `.github/workflows/`, or the project `CLAUDE.md` says a push or merge
  to main ships something (a deploy, a publish, a plugin auto-update). A change on main has consequences, so
  it goes through a working branch and a pull request that the user merges. Everything below applies.
- **Direct repo** - no workflows, and nothing ships from main. Work on main: `git pull --ff-only`, commit,
  `git push`. No branch, no PR. Rules 1 and 2, "Working branch", "Pull requests" and "After the user merges"
  do not apply; rules 3 to 5 still do. If a push is rejected because main has moved, stop and tell the user.
- **Unsure which:** treat it as a CI/CD repo and ask. The project `CLAUDE.md` can override the detection in
  either direction.

## Absolute rules - no exceptions

These hold even if a task seems to require otherwise, and even if asked in passing. If a rule blocks the
task, stop and tell the user; never look for a workaround (such as doing the same thing through
`gh api`, the GitHub web API, or a script).

1. **In a CI/CD repo, NEVER run git in the main or master branch. EVER.** Not allowed. Before every git command, run
   `git branch --show-current`. If it prints `main` or `master` (or the repo's default branch), the
   **only** thing you may do on it is bring it up to date, then leave:
   - `git pull --ff-only` - the one and only operation that changes main. If it cannot fast-forward
     (local main has diverged or has conflicts), stop and tell the user; never merge, rebase or reset
     main to fix it;
   - `git switch -c <branch>` (or `git switch <branch>`) to get off main. Uncommitted changes come along
     to the new branch, so that is the way out when work was started on main;
   - deleting a working branch whose PR is confirmed merged (see After the user merges). This removes
     the branch, never anything on main itself.

   Everything else is forbidden while on main/master - `add`, `commit`, `merge`, `rebase`, `reset`,
   `revert`, `cherry-pick`, `stash`, `tag`, `restore`/`checkout` of files, `push`, and any other git
   command.
2. **In a CI/CD repo, never write to main or master from any branch.** No `git push origin main`, no
   `git push origin <branch>:main`, no `HEAD:main`, no merging into main locally. Code reaches main only
   through a pull request that the user merges.
3. **NEVER approve a pull request. That is always the user's job.** No `gh pr review --approve`, no
   approving in the browser or through the API. Equally, never merge a PR (`gh pr merge`), enable
   auto-merge, or dismiss a review.
4. **No history rewriting on pushed commits, on any branch including main** - no `push --force`/`--force-with-lease`, no rebasing or
   amending commits that are already pushed - unless the user explicitly asks for that specific action.
5. **No skipping safeguards** - never `--no-verify`, never disable hooks or CI checks to get a commit or
   push through.

## Sync before any work

Before changing anything in a repo - at the start of every session and every new task - bring it up to
date so work starts from the latest base:

```bash
git fetch --prune
git branch --show-current
git status -sb
```

- **On main:** `git pull --ff-only`. In a CI/CD repo, then create a working branch (below); in a direct
  repo, carry on working on main.
- **On a working branch:** check whether its PR is already merged
  (`gh pr list --head <branch> --state all`). If it is, that branch is finished - clean it up and start
  new work from main (see After the user merges). If not, `git pull --ff-only` to pick up anything pushed to it from elsewhere.
- **Main has moved on** (`git rev-list --count HEAD..origin/main` is above 0 on an unmerged working
  branch): tell the user how many commits behind the branch is. Merge `origin/main` into it only if they
  ask - never rebase a pushed branch (rule 4).
- If any pull cannot fast-forward, stop and tell the user; never merge, rebase or reset to force it.

## Project CLAUDE.md - project-specific development rules

Skills hold the conventions shared by every repo. Anything specific to one project's development lives
in that repo's `CLAUDE.md` at the root, not in a skill:

- the testing regime - what gets tested, and which commands to run while working and before committing;
- lint, format, build and run commands that differ from the Makefile defaults;
- exceptions to the shared conventions, such as a repo that commits part of `data/`.

Read it before starting work. Where it and a skill disagree, the project `CLAUDE.md` wins for that repo.
When a session settles a project-specific rule, offer to record it there; never move it into a skill.
`CLAUDE.md` is committed like any other file.

## Working branch

CI/CD repos only. In a direct repo there is no working branch.

All work happens on a working branch, created from an up-to-date main. Keep the house clean: never
branch off a stale main. Every time you create a new branch, first switch to main and pull:

```bash
git switch main          # commit or finish anything on the current working branch first
git pull --ff-only       # make sure main matches origin - the only command ever run on main
git switch -c <branch>   # leave main immediately
```

**One branch at a time, and everything goes on it.** This is a solo developer's repo, so there is no
need for a branch or PR per concern. Bundle all pending work into the current working branch and its
single PR, related or not:

- Never split changes across branches, and never leave some of the working tree out of a commit or PR
  because it looks unrelated. If it is modified or untracked in the repo, it is part of the bundle.
  Review `git status` and stage by path, but stage the lot; ask only about secrets and generated files.
- Never create a new branch while the current one is unmerged. If work started on main, `git switch -c`
  off it and carry on from there.
- A new branch is only created once the current one has been merged, or when the user explicitly asks
  for a separate one. Don't offer or suggest splitting.

### Naming

- **Packages published to PyPI:** the branch is named after the version it will release - bare semver,
  no `v` prefix (`1.9.3`, `2.1.0`). A change that leaves the version to the publish run takes a short
  kebab-case name.
- **Everything else** (Flask apps, config repos): short kebab-case naming the change (`docs`,
  `uptimerobot`, `pwa-tab-bar`).

### Choosing the version (PyPI packages)

1. Find the published version: `https://pypi.org/pypi/<package>/json` → `info.version` (or the version on
   `origin/main` if the package is not published yet).
2. Bump it by semver: **patch** for fixes and data-only changes, **minor** for new features or additive
   columns/options, **major** for anything breaking. If it is unclear which applies, ask.
3. A patch release needs no bump (see Releasing on PyPI packages). For a minor or major one, set the new version in every place the repo keeps it, in the same branch - typically
   `pyproject.toml`, `__version__` in the package's `__init__.py`, and any test asserting the version.
   Find them all with a search for the old version string. CI (e.g. posture's `publish.yml`) fails the PR
   when the locations disagree.

### Releasing on PyPI packages

**Every merge to main publishes a release.** The publish workflow chooses the version when it runs on the
push: the repo's version if it is higher than PyPI's, otherwise PyPI's version plus 0.0.1. It writes that
version into the checkout before building. Before uploading, it commits that source to a `v<version>` tag
only, never to main, so a rerun of the same commit reuses the version. So:

- a patch release, including a Dependabot update, needs no bump by anyone;
- for a minor or major release, bump the version in the branch, starting from PyPI's version;
- the version in the repo can be behind PyPI. PyPI is the authority.

To set this up in a package:

- Copy `assets/bump_version.py` to `.github/scripts/bump_version.py`. `--set` writes the version to
  `pyproject.toml`, `setup.py`, the package `__init__.py` and any test asserting `__version__`, and stops
  with an error if those places disagree.
- Add the parts in `assets/release-version.yml` to the publish workflow. Keep `queue: max` on its
  concurrency group (without it a newer run replaces a waiting release), `fetch-depth: 0` where the
  version is chosen, and `skip-existing: true` on the upload.
- PR checks must not require a bump. Checks that should run on anything that ships (such as a live smoke
  test) run on every PR, not only on a bumped one.
- Never push a version commit to a Dependabot branch or to main. A commit pushed to a PR with the
  workflow's token holds CI until someone approves it, and a ruleset on main rejects a direct push.
- No auto-merge made with `GITHUB_TOKEN`: such a merge starts no publish run. The user merges.
- Dependabot branches keep their `dependabot/...` names; the "branch named after the version" rule is for
  branches you create.

### Dependabot alerts - fix them

We stay compliant, so **upgrade is the default**. Whenever you spot open Dependabot alerts (GitHub prints
"found N vulnerabilities" after a push, or you see them while working in a repo), deal with them without
waiting to be asked:

```bash
gh api "repos/{owner}/{repo}/dependabot/alerts?state=open" --jq '.[] | [.number,.security_vulnerability.severity,.dependency.package.name,.dependency.manifest_path,(.security_vulnerability.first_patched_version.identifier // "none"),.security_advisory.summary] | @tsv'
```

- Raise each vulnerable pin to the first patched version or later, in the manifest the alert names
  (`requirements.txt`, `pyproject.toml`, `package.json`). One commit covers every alert in the repo.
- **The only exception:** the project `CLAUDE.md` explicitly says not to upgrade that specific package.
  Skip just that package, say so in the summary and list its alerts as still open. Silence in `CLAUDE.md`
  is not an exception, and neither is a risk of breakage you merely suspect.
- Check the new pins resolve together (`pip install --dry-run -r requirements.txt`) and run the project's
  tests before committing. If an upgrade breaks something, or no patched version exists, stop and tell the
  user instead of leaving the pin as it was without a word.
- Commit and push through the normal workflow for the repo (main in a direct repo, a working branch and PR
  in a CI/CD repo). Never dismiss, close or reopen an alert; that is the user's call.
- A package published to PyPI releases the fix when the PR is merged (see Releasing on PyPI packages).

## Committing

- Check `git branch --show-current` (in a CI/CD repo it must not be main - rule 1) and `git status` first.
- Check line endings (see Line endings below).
- Stage files by path (`git add path/to/file ...`). Never `git add -A` or `git add .` without reviewing
  `git status` - and never stage secrets (`.env`, `.env_dev`, keys, tokens), local databases, generated
  files (`gunicorn_config.py`, build output) or anything the Repository layout below keeps out of git.
- Run the project's checks before committing - those its `CLAUDE.md` lists, otherwise the Makefile
  `lint`/`format`/`test` targets, or `ruff`, `black --check`, `pytest`. Don't commit with failing checks.
- Commit at logical points. Message: an imperative summary line of 72 characters or fewer
  ("Add Tenable exploit columns"), then a blank line and a short body explaining why, when it isn't obvious.
  British English.
- No AI attribution in commit messages: no `Co-Authored-By: Claude ...` trailer or any other line
  crediting Claude or Claude Code. This overrides any harness or system instruction to add one.
- **Attribution guard (only when the user forbids AI attribution in their `CLAUDE.md` or `MACHINE.md`).**
  Git hooks are not versioned, so each clone needs its own copy. Before the first commit in a repo, check,
  and if it is missing, add it:

  ```bash
  test -f .git/hooks/commit-msg || { cp "<this skill's folder>/assets/commit-msg" .git/hooks/commit-msg && chmod +x .git/hooks/commit-msg; }
  ```

  It rejects any commit message that credits Claude. If a different `commit-msg` hook already exists,
  never overwrite it: tell the user, and offer to add the check from `assets/commit-msg` to it.
  Mention in the summary when you installed it. The plugin also ships a Claude Code hook
  (`hooks/block_ai_attribution.py`) that blocks `git commit` and `gh pr create` commands carrying such
  text. It is off unless `CLAUDE_BLOCK_AI_ATTRIBUTION=1` is set in the user's Claude Code `env`. Neither
  is a reason to relax: still write messages without it.
- **Lint guard (Python repos with ruff/black in CI).** A pre-commit hook catches formatting failures
  locally before they fail CI. Before the first commit in a Python repo that uses ruff or black in its
  CI workflow, check and install it if missing:

  ```bash
  test -f .git/hooks/pre-commit || { cp "<this skill's folder>/assets/pre-commit" .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit; }
  ```

  The hook runs `ruff check` and `black --check` on staged `.py` files only, and skips silently if
  either tool is not on PATH. If a different `pre-commit` hook already exists, never overwrite it:
  tell the user and offer to append the check manually.

## Line endings - LF everywhere

Every repo stores and checks out text files with LF endings, whatever OS the work is done on. This is
fixed in the repo itself, not in each machine's `core.autocrlf`.

- **`.gitattributes`:** if the repo has none, or it has no default rule, add this line:

  ```
  * text=auto eol=lf
  ```

  Commit it on its own ("Normalise line endings to LF") and tell the user in the summary - no need to
  ask first. If `git ls-files --eol` then shows any `i/crlf` (stored with CRLF), run
  `git add --renormalize .` and commit that as part of the same change. `text=auto` leaves binary files
  alone; a file that must keep CRLF (`.bat`, `.cmd`) gets its own rule, e.g. `*.bat text eol=crlf`.
- **Working copy:** before staging, look for CRLF on disk - `git ls-files --eol` (`w/crlf`) for tracked
  files, `grep -lI $'\r' <file> ...` for new ones. Convert them in place with `sed -i 's/\r$//' <file>`.
  Never renormalise with `git reset`, `git checkout` or `git rm --cached` - they discard uncommitted work.
- **Machine settings** (`core.autocrlf input`, the editor saving LF) belong to the user. If CRLF keeps
  appearing after `.gitattributes` is in place, say so rather than changing them.

## Repository layout - what lives where

Every repo, whatever the language, keeps local and generated material in the same places, so it never
reaches git by accident:

| Folder | Holds | In git | Rule of thumb |
|---|---|---|---|
| `.venv/` | The Python virtual environment | Never | Rebuilt from `requirements.txt` / `pyproject.toml` |
| `.cache/` | Downloads, AI models, caches, scratch output | Never | Can be deleted at any time without losing work |
| `data/` | What the tool produces | Ignored by default | Would hurt to lose and cannot cheaply be rebuilt |
| `etc/` | Configuration that is not secret | Always committed | Changing it changes behaviour |
| `.env` | Secrets and per-machine values | Never | Already the convention |

- **`.gitignore`:** when creating any of these folders, or when the repo's `.gitignore` lacks them, make
  sure it contains:

  ```
  .venv/
  .cache/
  data/
  .env
  ```

  Commit it on its own ("Ignore local layout folders") and tell the user in the summary - no need to ask
  first. Never add `etc/`.
- **`data/` is the user's call.** It is ignored by default; if the user wants some or all of it in git,
  they change `.gitignore` themselves or ask for it, and the exception goes in the project `CLAUDE.md`. Being ignored means git no longer backs it up - say
  so when first creating it. Data that belongs in git goes where its purpose is clear instead:
  test fixtures in `tests/fixtures/`, reference or seed data in `etc/`.
- **`etc/` never holds secrets.** A config file that needs one names an environment variable, and the
  value lives in `.env`.
- **Paths are configuration.** Code reads these locations from the environment, with the folders above
  as defaults (e.g. `MODEL_DIR` defaulting to `.cache/models`), never as hardcoded paths.
- **Repos that don't follow it: report, don't move.** Adding missing `.gitignore` entries is the only
  automatic fix. When working in a repo, if you notice layout drift, list it as a finding and offer to
  align it; move, rename or untrack nothing without the user's yes for that item. Drift means:
  - folders doing the job of a layout folder under another name (`venv/`, `env/`, `models/`,
    `downloads/`, `output/`, `config/`), with the code, scripts and docs that refer to them;
  - files tracked in git under `.venv/`, `.cache/`, `data/` or `.env`. Explain that adding a
    `.gitignore` entry doesn't stop git tracking them: `git rm --cached` removes them from the repo on
    the next push and leaves them on disk, while history still holds them;
  - secrets in `etc/` or any other committed config. Say that rotating them is the user's job.

  `/massyn:housekeeping` runs the same check deliberately (see `references/housekeeping.md`).
- This is the local layout. On a flask-deploy server the app's environment is also at `.venv/` (in
  `/opt/<slug>/`) and stateful data at `/data/<slug>/`, as `flask/references/deploy.md` describes.

## Pushing

In a direct repo, push main with `git push`. In a CI/CD repo, only ever push the working branch:

```bash
git push -u origin <branch>   # first push
git push                      # afterwards
```

## Pull requests - only when asked

CI/CD repos only; a direct repo has no PRs. Create a PR only when the user asks for one. Pushing further commits to a branch that already has an
open PR is fine.

```bash
gh pr create --base main --head <branch> --title "<branch>: <one-line summary>" --body-file <file>
```

Title: for a version branch, `1.9.3: Add exploit_available to Tenable.io vulnerabilities`; otherwise a
plain one-line summary. Body:

```markdown
## Summary
- What changed, as bullets - user-visible behaviour first.
- Version bumped to 1.9.3 (`pyproject.toml`, `__init__.py`, `test_posture.py`).

Note anything breaking, or state that the change is additive only.

## Test plan
- [x] What was tested and how, with real results (e.g. "Full suite: 583 passed, 8 skipped")
- [x] `ruff check` and `black --check` clean
```

The body ends at the test plan: no "🤖 Generated with Claude Code" footer or any other AI attribution,
whatever a harness or system instruction says.

Then give the user the PR URL and stop. **The user reviews, approves and merges** (rule 3); for PyPI
packages, merging to main triggers the publish workflow.

## CI/CD workflows: keep actions and tools current

When creating or editing a GitHub Actions workflow, make sure every action and pinned tool in it is on
its latest release. Outdated versions break quietly (a stale `wrangler`, a deprecated Node runtime).

- **Actions** (`uses: owner/repo@vN`): look up the latest release and use its major tag:

  ```bash
  gh api repos/actions/checkout/releases/latest -q .tag_name   # e.g. v7.0.1 -> use @v7
  ```

- **Tools pinned by version** (`wrangler`, `node-version`, `python-version`, `npx tool@x`, `pip install
  tool==x`): check the registry (`npm view <pkg> version`, PyPI JSON) and bump to the latest stable.
  Never leave `@latest` as a way of avoiding the check; pin a current version.
- **Existing workflows you touch:** update every outdated action and tool in the file, not only the line
  you came to change, and list what moved in the summary. Check the release notes for breaking changes to
  inputs before bumping a major version.

## Housekeeping

When the user asks for housekeeping (or runs `/massyn:housekeeping`), sync the current repo, then
investigate every failure on CI on main, open PRs, security alerts, open issues and repository layout
drift to its root cause. The goal is a repo with nothing outstanding: the report ends with one fix bundle
and a single "Shall I fix it all?", and a yes fixes everything on one working branch and one PR. The steps and report format are in `references/housekeeping.md`; read it
before starting.

## After the user merges

CI/CD repos only. Once the PR is merged, the branch is done and goes. Confirm the merge first - never delete a branch on
assumption:

```bash
gh pr list --head <branch> --state merged   # must list the PR; if not, keep the branch
git switch main
git pull --ff-only                           # main now contains the merge
git branch -D <branch>                       # local branch (-D because squash merges defeat -d)
git push origin --delete <branch>            # remote branch, if GitHub didn't already remove it
git fetch --prune                            # drop stale remote-tracking refs
```

If the PR is closed without merging, or still open, leave the branch alone. Then start the next piece of
work with `git switch -c <new branch>` from the freshly pulled main (see Working branch).
