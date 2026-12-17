"""Shared analysis state for machine-gnostics: one JSON file per analysis, read by every surface.

  python status.py init    --state analysis_state.json --question "..." --library-version 0.0.8
  python status.py event   --state analysis_state.json --stage 3 --status done --text "Removed 0 readings"
  python status.py decide  --state analysis_state.json --key dedup --question "Repeated rows?" \
                           --option "Keep as separate readings" --option "Drop repeats"
  python status.py choose  --state analysis_state.json --key dedup --choice "Keep as separate readings"
  python status.py show    --state analysis_state.json [--format text|markdown]

Stage numbers and names follow the machine-gnostics manager skill. Pending decisions allow 2 to 4
options, the most AskUserQuestion can show as buttons. The first option is the recommended one.
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

STAGES = {
    0: "Setup", 1: "Question and decision", 2: "Data intake", 3: "Clean",
    4: "Explore", 5: "Split", 6: "Model", 7: "Test once", 8: "Verify", 9: "Report",
}
STATUSES = {"pending", "active", "done", "waiting", "failed"}
MARK = {"pending": "[ ]", "active": "[>]", "done": "[x]", "waiting": "[?]", "failed": "[!]"}


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load(path):
    p = Path(path)
    if not p.exists():
        sys.exit(f"STOP: no state file at {path}; run init first")
    return json.loads(p.read_text())


def save(path, state):
    Path(path).write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def check_stage(n):
    if n not in STAGES:
        sys.exit(f"STOP: stage must be 0 to 9, got {n}")


def cmd_init(a):
    if Path(a.state).exists():
        sys.exit(f"STOP: {a.state} exists; delete it or choose another name")
    state = {
        "version": 1, "question": a.question, "library_version": a.library_version,
        "stages": {str(k): {"name": v, "status": "pending"} for k, v in STAGES.items()},
        "events": [{"time": now(), "stage": 0, "text": "Analysis started"}],
        "decisions": {"pending": [], "made": []},
        "verdict": None, "next_step": None,
    }
    save(a.state, state)
    print(f"initialised {a.state}")


def cmd_event(a):
    state = load(a.state)
    check_stage(a.stage)
    if a.status not in STATUSES:
        sys.exit(f"STOP: status must be one of {sorted(STATUSES)}")
    state["stages"][str(a.stage)]["status"] = a.status
    state["events"].append({"time": now(), "stage": a.stage, "text": a.text})
    if a.next_step is not None:
        state["next_step"] = a.next_step
    elif a.status == "done":
        state["next_step"] = None  # the old next step described this stage; do not show it after
    if a.verdict is not None:
        state["verdict"] = a.verdict
    save(a.state, state)
    print(f"stage {a.stage} {STAGES[a.stage]}: {a.status}")


def cmd_decide(a):
    state = load(a.state)
    if not 2 <= len(a.option) <= 4:
        sys.exit("STOP: a decision needs 2 to 4 options (AskUserQuestion shows at most 4)")
    if any(d["key"] == a.key for d in state["decisions"]["pending"]):
        sys.exit(f"STOP: decision {a.key} is already pending")
    state["decisions"]["pending"].append({"key": a.key, "question": a.question, "options": a.option})
    state["events"].append({"time": now(), "stage": None, "text": f"Decision needed: {a.question}"})
    save(a.state, state)
    print(f"pending decision {a.key}")


def cmd_choose(a):
    state = load(a.state)
    pend = [d for d in state["decisions"]["pending"] if d["key"] == a.key]
    if not pend:
        sys.exit(f"STOP: no pending decision {a.key}")
    d = pend[0]
    if a.choice not in d["options"]:
        sys.exit(f"STOP: {a.choice!r} is not one of the options for {a.key}")
    state["decisions"]["pending"].remove(d)
    state["decisions"]["made"].append({"key": a.key, "question": d["question"], "choice": a.choice, "time": now()})
    state["events"].append({"time": now(), "stage": None, "text": f"Decided: {d['question']} -> {a.choice}"})
    save(a.state, state)
    print(f"decided {a.key}: {a.choice}")


def render_text(state):
    out = [f"Analysis: {state['question']}", f"Library: machinegnostics {state['library_version']}", "", "Progress"]
    for k, v in state["stages"].items():
        out.append(f"  {MARK[v['status']]} {k}. {v['name']}")
    out += ["", "Latest events"]
    for e in state["events"][-5:]:
        stage = f"stage {e['stage']}" if e["stage"] is not None else "decision"
        out.append(f"  {e['time']}  {stage}: {e['text']}")
    if state["decisions"]["pending"]:
        out += ["", "Decisions needed"]
        for d in state["decisions"]["pending"]:
            out.append(f"  {d['question']}")
            for i, o in enumerate(d["options"], 1):
                out.append(f"    {i}. {o}{' (recommended)' if i == 1 else ''}")
    if state["verdict"]:
        out += ["", f"Verdict so far: {state['verdict']}"]
    if state["next_step"]:
        out += [f"Next step: {state['next_step']}"]
    return "\n".join(out)


def render_markdown(state):
    lines = [f"**Analysis:** {state['question']}  ", f"**Library:** machinegnostics {state['library_version']}", "",
             "| Stage | Status |", "|---|---|"]
    names = {"done": "done", "active": "in progress", "waiting": "waiting for you", "failed": "failed", "pending": "not started"}
    for k, v in state["stages"].items():
        lines.append(f"| {k}. {v['name']} | {names[v['status']]} |")
    if state["decisions"]["pending"]:
        lines += ["", "**Decision needed**"]
        for d in state["decisions"]["pending"]:
            lines.append(f"- {d['question']} Options: " + "; ".join(d["options"]))
    if state["verdict"]:
        lines += ["", f"**Verdict so far:** {state['verdict']}"]
    if state["next_step"]:
        lines += ["", f"**Next step:** {state['next_step']}"]
    return "\n".join(lines)


def cmd_show(a):
    state = load(a.state)
    print(render_markdown(state) if a.format == "markdown" else render_text(state))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init"); s.add_argument("--state", required=True); s.add_argument("--question", required=True)
    s.add_argument("--library-version", required=True); s.set_defaults(f=cmd_init)
    s = sub.add_parser("event"); s.add_argument("--state", required=True); s.add_argument("--stage", type=int, required=True)
    s.add_argument("--status", required=True); s.add_argument("--text", required=True)
    s.add_argument("--next-step"); s.add_argument("--verdict"); s.set_defaults(f=cmd_event)
    s = sub.add_parser("decide"); s.add_argument("--state", required=True); s.add_argument("--key", required=True)
    s.add_argument("--question", required=True); s.add_argument("--option", action="append", default=[]); s.set_defaults(f=cmd_decide)
    s = sub.add_parser("choose"); s.add_argument("--state", required=True); s.add_argument("--key", required=True)
    s.add_argument("--choice", required=True); s.set_defaults(f=cmd_choose)
    s = sub.add_parser("show"); s.add_argument("--state", required=True)
    s.add_argument("--format", choices=["text", "markdown"], default="text"); s.set_defaults(f=cmd_show)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
