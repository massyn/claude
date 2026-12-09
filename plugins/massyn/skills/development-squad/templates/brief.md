# Project brief: <project name>

The first document every agent reads. Blue owns it and keeps it current. One page. Detail lives in the documents it points to.

## What we are building
<Two or three sentences: what it is, who it is for, why it matters.>

## Success looks like
- <Measurable outcome from the SOW>

## Constraints and preferences
- Time and effort expectation: <...>
- Data sensitivity: <none | personal | financial | other>
- Hosting: <preference or "decide in Design">
- Branding and tone: <...>
- Integrations: <...>

## Stack and skills
- Stack: <language, framework, database, or "decide in Design">
- Skills that apply: <for example `massyn:python`, `massyn:flask`, `massyn:devops`>

## Who the agents are
The squad is a team of specialist agents, each named by a colour. The colour is the permanent identifier. The Name
column is the user's own name for that persona, blank unless the user has renamed it. Blue uses the name when talking
to the user. Only Blue talks to the user.

Status is `commissioned`, `on call` or `not needed`, with a one-line reason for every optional colour. Blue, White,
Purple, Orange, Black and Grey are always commissioned. The roster is provisional until the design approval gate.

| Colour | Name | Role | What they do | Status | Reason |
|--------|------|------|--------------|--------|--------|
| Blue | | Project manager | Coordinates the work, keeps status, is the user's only contact and presents the gates. Does not make decisions the others own. | commissioned | always |
| White | | Product owner | Turns the request into the SOW and backlog, guards scope, and accepts each slice against what was asked. | commissioned | always |
| Green | | UX and visual designer | Designs flows, screens and the design system, and checks built screens against it. | <status> | <e.g. has a web interface> |
| Yellow | | Data modeller | Designs the data model, integrity rules and data lifecycle, and reviews migrations. | <status> | <e.g. one flat file, trivial data> |
| Purple | | Solution architect | Makes and records technical decisions, plans the slices and reviews the code as a quality gate. | commissioned | always |
| Orange | | Coder | Builds one slice at a time to the approved design, with tests. | commissioned | always |
| Black | | Tester | Writes acceptance tests first, verifies each slice, keeps the defect log and gives the readiness view. | commissioned | always |
| Red | | Security | Models threats, reviews each slice and hardens the result. Blocks on serious findings. | <status> | <e.g. holds personal data> |
| Brown | | DevOps | Sets up hosting, CI/CD and the walking skeleton, deploys, and tests backup and restore. | <status> | <e.g. runs locally only> |
| Grey | | Documentation | Writes the README, user guide, runbook and handover pack. | commissioned | always |

Blue is the project manager, not the decision maker: the user decides. Any agent may formally disagree with a decision
(a dissent), and the user sees it in the agent's own words.

Execution mode: <sub-agents | separate sessions>

Squad and cost confirmed by the user: <date, with any changes to colours or models, or "not yet">

## Where we are
- Phase: <1 to 7 and name>
- Current slice: <name or "none">
- Next gate: <which, and what the user will be asked>

## Following progress
Run `mkdocs serve` in the project root and open http://127.0.0.1:8000. The site updates as the squad works.

## Key documents
- SOW: `.project_management/sow.md`
- Status: `.project_management/status.md`
- Assumptions: `.project_management/assumptions.md`
- Decisions: `.project_management/decisions/`
- Backlog: `.project_management/backlog.md`

## Ground rules for this project
- <Anything specific the user said that every agent must respect>
