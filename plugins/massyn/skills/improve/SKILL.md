---
name: improve
description: Review how instructions are layered across the user's machine and repos, and consolidate them - move universal conventions found in CLAUDE.md files into the shared skills, personal and machine-specific rules into ~/.claude/MACHINE.md, and leave project nuances in the project CLAUDE.md. Use when the user asks to improve, consolidate, tidy or audit CLAUDE.md files, skills or ways of working, asks "what should become a skill", or runs /massyn:improve.
---

# Improve - keep the layers of instruction in their right place

Instructions live in four layers. A rule belongs in exactly one of them, the most specific layer that
still covers every place the rule applies.

| Layer | Holds | Shared with others? |
|---|---|---|
| Plugin skills (`massyn`) | Conventions anyone could adopt: stack rules, git workflow, layout, testing | Yes - public, auto-updating |
| `~/.claude/MACHINE.md` | Personal preferences and facts about this computer: spelling, writing style, local paths, tools, personal rules | No |
| `~/.claude/CLAUDE.md` | A few lines that import `@MACHINE.md` and point at the skills | No |
| Project `CLAUDE.md` | How this one project differs: its stack choices, commands, exceptions | With the project |

**Precedence:** the project `CLAUDE.md` wins over `MACHINE.md`, which wins over a skill. A project may
override any convention; say so in the file when it does, and why.

## Classifying a rule

Ask in this order:

1. **Would it help someone who has never met this user?** (a Flask layout rule, a branch workflow, a
   testing convention) -> a skill. Skills are public: no personal names, hosts, paths, tokens or
   preferences, and nothing that only suits one person's taste.
2. **Is it a preference or fact about this user or computer?** (British English, no emdashes, where
   repos live, which Citadel rooms exist, forbidding AI attribution) -> `MACHINE.md`.
3. **Is it true only for one project?** -> that project's `CLAUDE.md`.

A rule found in several repos' `CLAUDE.md` files is a candidate for 1 or 2. A rule in a project file that
repeats a skill word for word is redundant: remove it. A rule that contradicts a skill is either a real
project exception (keep, and mark it as one) or drift (report it).

## Procedure

Work read-only until the user has agreed what to change.

1. **Sync** the plugin repo (`claude`) per the `devops` skill, so skills are current.
2. **Inventory.** Read every `CLAUDE.md` in the repos under the user's code directory (and any
   `.claude/CLAUDE.md`), `~/.claude/CLAUDE.md` and `~/.claude/MACHINE.md`, and the skill descriptions.
   Do not read `.env` files or anything secret.
3. **Find the candidates:**
   - rules repeated across repos (the same instruction in three or more places);
   - project rules that duplicate or contradict a skill;
   - rules in `~/.claude/CLAUDE.md` that are not an import or pointer, and so belong in `MACHINE.md`;
   - rules inside a skill that are personal rather than universal;
   - lessons from the current session that a new session would otherwise have to rediscover.
4. **Report** (format below), then stop and wait for the user to choose items.
5. **Apply only the chosen items**, each in its own place:
   - **Skills:** in the `claude` repo, on a working branch with one pull request, following `devops`.
     Write in the skill's existing style and keep it universal.
   - **`MACHINE.md`:** edit directly; it is local to the machine.
   - **A project `CLAUDE.md`:** edits belong to that repo. Only change one the user named, on that
     repo's own branch and pull request per `devops`, and never touch other files there.
6. Say what moved where, and what remains.

Never delete a rule from its old home until it exists in the new one.

## Report

One list, grouped by action, each item one line with the repos involved:

- **Move to a skill:** rule - found in repos - proposed skill and section.
- **Move to MACHINE.md:** rule - where it is now.
- **Remove (duplicates a skill):** repo - rule - the skill that already says it.
- **Drift (contradicts a skill):** repo - rule - the skill rule - exception or fix?
- **Leave:** a one-line count of project-specific rules, with no detail.

End with "Which of these shall I apply?" and wait.

## Keeping it going

When a session settles a way of working that a fresh session would not know, offer to record it in the
right layer using the rubric above, rather than leaving it in the conversation.
