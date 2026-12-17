# Status, progress and decisions

The plugin shows the same status in every place it is used, so each user sees the same layout. One state file is the single source. The chat, Claude Code and any side panel read that file and never keep their own copy.

## The state file

- Name: `analysis_state.json`, in the analysis folder, next to the script and the report.
- Written by: `${CLAUDE_PLUGIN_ROOT}/skills/machine-gnostics/scripts/status.py`. Do not edit it by hand.
- Stages are fixed: 0 Setup, 1 Question and decision, 2 Data intake, 3 Clean, 4 Explore, 5 Split, 6 Model, 7 Test once, 8 Verify, 9 Report. Stage 4b (analyst review) is recorded under stage 4.
- Statuses: `pending`, `active`, `done`, `waiting` (the user must answer), `failed`, `skipped` (the path does not use this stage, for example stages 5 to 7 when no model is fitted).

## When to write it

1. **Stage 0, start:** `status.py init --state analysis_state.json --question "<decision in one sentence>" --library-version <version>`.
2. **Each stage start and end:** `status.py event --stage <n> --status active|done --text "<what happened, with the numbers>"`. Add `--next-step "<one sentence>"` when the next action is clear.
3. **When a decision is needed:** `status.py decide --key <key> --question "<question>" --option "<first, recommended>" --option "<second>"`, then show the card (below).
   For a question with a typed answer (a follow-up question from stage 4b, the tolerance, the test fraction and seed), use `decide` with no `--option`. It appears on the card and the dashboard as "type your answer".
4. **When the user answers:** `status.py choose --key <key> --choice "<the answer, exactly as an option>"`.
5. **At the verdict and the end:** `status.py event --stage 9 --status done --verdict "<verdict in one sentence>"`.

Every event text carries the numbers it reports, for example "14 readings after filter Q=40, Te=350, alpha=0".

## The dashboard

One page, the same layout for every user: the question waiting for an answer, the next step, a map of the ten stages (each with a one-line explanation), the data, the results so far, the error-bar plots, the choices made, recent activity, and a glossary of every term on the page. It is written from the state file and `audit.json`, never by hand, so it cannot disagree with the report.

`status.py html --state analysis_state.json` writes `dashboard.html` next to the state file (it finds `audit.json` there; pass `--audit` otherwise).

- **When:** after the audit (stage 4) and at every later stage change or decision. Before the audit it has no results to show, so the card alone is enough.
- **claude.ai, desktop chat, Cowork:** show `dashboard.html` to the user as a page they can open beside the chat, and refresh it at each update. Say one line about what changed.
- **Claude Code:** write the file, then print the text card, which ends with the dashboard path. On the first write, offer to open it: `open dashboard.html` (macOS), `xdg-open dashboard.html` (Linux), `start dashboard.html` (Windows). Run the command only when the user agrees.
- The page shows the state; it takes no input. Answers are given in the chat, with the buttons or the numbered list.

## What the user sees in the online chat

At every stage change and before every decision, post the markdown card:

`status.py show --state analysis_state.json --format markdown`

The card has four parts in this order: the question and library, the stage table, the decision needed (if any), and the verdict so far and the next step. Keep the card as it is; do not add other layouts.

When a decision is pending, ask it with AskUserQuestion, using the same options as the card. Put the recommended option first and label it "(recommended)". AskUserQuestion shows at most four options, so a decision has two to four options. Free-text answers, such as the agreement tolerance, use the text form of the question.

## What the user sees in Claude Code

Print the text card instead:

`status.py show --state analysis_state.json --format text`

Then give the next action as a numbered choice: "Reply 1 to keep the repeated rows as separate readings, or 2 to drop them." Claude Code has no buttons, so the numbers are the choice.

## Fixed decisions, by stage

These are the only decision sets the plugin uses. Each has the recommended option first.

| Key | When | Options |
|---|---|---|
| `mixed_conditions` | Stage 2: the readings come from different conditions | Analyse each condition separately (recommended); Pool them and state it in the report |
| `repeated_rows` | Stage 3: repeated rows found | Keep as separate readings (recommended); Drop the repeats |
| `homogeneity_failed` | Stage 4: the readings are not one process | Fit each group separately (recommended); Show me how to group the readings |
| `cluster_round` | Stage 4, audit loop, each round (at most 5) | Remove the outlier group and check again (recommended); Stop and keep all readings |
| `report_format` | Stage 9 | Word document (recommended); PDF; HTML page |
| `verify` | Stage 8, before the report | Run the separate verifier (recommended); Stop and do not report yet |

Free-text decisions, asked as questions, not buttons:
- The agreement tolerance for a comparison. The user types a value, set before the fit.
- The test fraction and seed for a model split.
- Answers to the follow-up question cards from stage 4b.

## Rules

- The card and the Claude Code text come from the state file. Never write a status by hand in the chat.
- Every decision recorded in the state file also goes into the report, under the stage it belongs to.
- If the state file is missing, run `init` before the next stage. If a decision is still pending, do not start the next stage.
- A side panel, if one is built later in Claude Code or the Desktop app's Code tab, reads the same file. It does not change the file.
