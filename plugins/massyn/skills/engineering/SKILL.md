---
name: engineering
description: Language-agnostic engineering standards for writing, changing or reviewing code - project structure (group by functional concern, one reason per file, helpers only when reused) and code quality (real implementations, simple designs, explicit error handling, root causes over quick fixes). Use before writing, modifying or reviewing code in any language, alongside the stack skill (python, flask).
---

# Engineering standards

These apply to any code, whatever the language. Stack skills (`python`, `flask`) add their own rules on top.

## Project structure

- Group code by functional concern, not by type.
- A file should have one clear reason to exist. If you cannot describe its purpose in a sentence, split it.
- Do not extract a helper function unless it is reused or genuinely simplifies a complex body of logic. An
  inner function or inline expression is preferable to a private module-level function used in one place.
- Do not grow a single file to accommodate new concerns. Create a new file instead.
- If a file exceeds 400 lines, treat it as a signal to reconsider its structure, not a limit to write up to.

## Code quality

- Implement actual functionality: no mock, placeholder or stub code.
- Prefer simple, concise solutions. Favour designs that are easy to extend without major refactoring.
- Handle errors explicitly. Never fail silently.
- Give variables sensible defaults, and make them configuration options where appropriate.
- Find root causes. No temporary fixes; hold senior developer standards.
- For non-trivial changes, pause and ask "is there a more elegant way?". Skip this for simple, obvious fixes.
- If a solution feels hacky, step back and implement the elegant one instead.
