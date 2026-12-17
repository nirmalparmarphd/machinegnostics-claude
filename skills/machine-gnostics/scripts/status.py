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
STATUSES = {"pending", "active", "done", "waiting", "failed", "skipped"}
MARK = {"pending": "[ ]", "active": "[>]", "done": "[x]", "waiting": "[?]", "failed": "[!]", "skipped": "[-]"}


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
    if len(a.option) == 1 or len(a.option) > 4:
        sys.exit("STOP: give 2 to 4 options (AskUserQuestion shows at most 4), or none for a typed answer")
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
    if d["options"] and a.choice not in d["options"]:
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
            if not d["options"]:
                out.append("    (type your answer)")
    if state["verdict"]:
        out += ["", f"Verdict so far: {state['verdict']}"]
    if state["next_step"]:
        out += [f"Next step: {state['next_step']}"]
    board = Path(state.get("_path", ".")).parent / "dashboard.html"
    if board.is_file():
        out += ["", f"Dashboard: {board} (open it in a browser for the full view)"]
    return "\n".join(out)


def render_markdown(state):
    lines = [f"**Analysis:** {state['question']}  ", f"**Library:** machinegnostics {state['library_version']}", "",
             "| Stage | Status |", "|---|---|"]
    names = {"done": "done", "active": "in progress", "waiting": "waiting for you", "failed": "failed", "pending": "not started", "skipped": "skipped"}
    for k, v in state["stages"].items():
        lines.append(f"| {k}. {v['name']} | {names[v['status']]} |")
    if state["decisions"]["pending"]:
        lines += ["", "**Decision needed**"]
        for d in state["decisions"]["pending"]:
            lines.append(f"- {d['question']} " + ("Options: " + "; ".join(d["options"]) if d["options"] else "Type your answer."))
    if state["verdict"]:
        lines += ["", f"**Verdict so far:** {state['verdict']}"]
    if state["next_step"]:
        lines += ["", f"**Next step:** {state['next_step']}"]
    return "\n".join(lines)


STAGE_HELP = {
    0: "Install the library and check that it works.",
    1: "Agree what the analysis must answer, and what decision it supports.",
    2: "Learn what each column means and which process each reading came from.",
    3: "Fix units and types. No reading is removed without your choice.",
    4: "Gnostic checks: one process or several, constant spread or not, typical value and ranges.",
    5: "Hold back test readings before any model is chosen.",
    6: "Fit the gnostic model beside the standard one, on the same readings.",
    7: "Score the final model on the held-back readings, once.",
    8: "An independent check re-computes every number from your data.",
    9: "The report, and the scripts that reproduce every number in it.",
}
GLOSSARY = [
    ("Reading", "One measured value."),
    ("Z0", "The gnostic typical value. It is learned from the readings, and readings that disagree with the rest pull it less than they pull the mean."),
    ("Typical data interval", "The range where the typical readings of the process fall (ZL to ZU)."),
    ("Tolerance interval", "How far Z0 would move if new readings arrived inside the typical range: the uncertainty of the centre (Z0L to Z0U). It is not a probability."),
    ("95% CI of the mean", "The classical interval for the mean, shown beside the gnostic pair. The two answer different questions."),
    ("One process (homogeneous)", "The readings look like they come from one mechanism, not a mixture of sources."),
    ("Spread (scedasticity)", "Constant: the scatter is the same across the range. Changing: it grows or shrinks with the level."),
    ("Fidelity", "How well one reading fits the process, from 0 to 1. Low fidelity is a reason to look at a reading, not to delete it."),
    ("S='auto'", "The scale the library picks from the data. Smaller scales zoom in on small clusters; larger ones give a smoother view."),
]
STATE_LABEL = {"done": "Done", "active": "In progress", "waiting": "Waiting for you", "failed": "Failed",
               "pending": "Not started", "skipped": "Skipped"}


def _img(path):
    import base64
    p = Path(path)
    return f"data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}" if p.is_file() else None


def _num(v, d=3):
    return f"{v:.{d}f}" if isinstance(v, (int, float)) else "–"


def render_html(state, audit, audit_dir):
    from html import escape as e
    logo = _img(Path(__file__).resolve().parents[3] / ".claude-plugin" / "icon.png")
    st = state["stages"]
    current = next((int(k) for k, v in st.items() if v["status"] in ("waiting", "active", "failed")), None)

    steps = "".join(
        f'<li class="s-{v["status"]}{" now" if int(k) == current else ""}"><span class="dot">{k}</span>'
        f'<b>{e(v["name"])}</b><small>{STATE_LABEL[v["status"]]}</small><p>{e(STAGE_HELP[int(k)])}</p></li>'
        for k, v in st.items())

    ask = ""
    for d in state["decisions"]["pending"]:
        opts = "".join(f'<li>{e(o)}{" <em>recommended</em>" if i == 0 else ""}</li>' for i, o in enumerate(d["options"]))
        how = ("Reply in the chat with the number, or click the option Claude shows."
               if d["options"] else "Type your answer in the chat.")
        ask += (f'<section class="ask"><h2>Your answer is needed</h2><p class="q">{e(d["question"])}</p>'
                f'{"<ol>" + opts + "</ol>" if opts else ""}<p class="how">{how}</p></section>')
    nxt = f'<section class="next"><h2>Next step</h2><p>{e(state["next_step"])}</p></section>' if state.get("next_step") else ""
    verdict = (f'<section class="verdict"><h2>Answer so far</h2><p>{e(state["verdict"])}</p></section>'
               if state.get("verdict") else "")

    data = results = plots = ""
    if audit:
        groups = audit["groups"]
        total = sum(g["n"] for g in groups)
        small = [g["group"] for g in groups if g.get("warning")]
        data = (f'<section><h2>Your data</h2><p class="big">{total} readings in {len(groups)} group(s)</p><ul class="chips">'
                + "".join(f'<li>{e(g["group"])}: {g["n"]}</li>' for g in groups) + "</ul>"
                + (f'<p class="warn">Fewer than 4 readings in {", ".join(map(e, small))}: results may not be reliable.</p>' if small else "")
                + f'<p class="muted">Library machinegnostics {e(str(audit.get("library_version", "")))}, every fit at {e(audit.get("scale", ""))}.</p></section>')
        rows = ""
        for g in groups:
            c, i, h, sc = g.get("classical", {}), g.get("intervals", {}), g.get("homogeneity", {}), g.get("scedasticity", {})
            peaks = g.get("shape", {}).get("peaks", [])
            one = "–" if "is_homogeneous" not in h else ("yes" if h["is_homogeneous"] else "no")
            if one == "yes" and len(peaks) > 1:
                one = f"yes, but {len(peaks)} peaks"
            rows += (f'<tr><td>{e(g["group"])}</td><td>{g["n"]}</td>'
                     f'<td>{_num(c.get("mean"))} [{_num(c.get("ci95_low"))}, {_num(c.get("ci95_high"))}]</td>'
                     f'<td><b>{_num(i.get("Z0"))}</b></td><td>{_num(i.get("Z0L"))} – {_num(i.get("Z0U"))}</td>'
                     f'<td>{_num(i.get("ZL"))} – {_num(i.get("ZU"))}</td><td>{one}</td>'
                     f'<td>{ {"homoscedastic": "constant", "heteroscedastic": "changing"}.get(sc.get("verdict"), "–") }</td></tr>')
        results = ('<section><h2>Results so far</h2><div class="scroll"><table><tr><th>Group</th><th>Readings</th>'
                   '<th>Mean [95% CI of the mean]</th><th>Z0</th><th>Tolerance interval</th><th>Typical data interval</th>'
                   f'<th>One process?</th><th>Spread</th></tr>{rows}</table></div>'
                   '<p class="muted">Every number comes from audit.py. Terms are explained at the bottom of this page.</p></section>')
        figs = "".join(f'<figure><img src="{src}" alt="Error-bar comparison, {e(g["group"])}"><figcaption>{e(g["group"])}</figcaption></figure>'
                       for g in groups for name in g.get("plots", []) if name.endswith("_errorbar.png")
                       for src in [_img(audit_dir / name)] if src)
        if figs:
            plots = ('<section><h2>Two lenses on the same readings</h2><p class="muted">Left: the classical mean and its 95% CI. '
                     'Right: Z0 with its tolerance interval (thick) inside the typical data interval (thin).</p>'
                     f'<div class="figs">{figs}</div></section>')

    made = "".join(f'<li><b>{e(d["question"])}</b> → {e(d["choice"])}</li>' for d in state["decisions"]["made"])
    log = "".join(f'<li><time>{e(ev["time"][11:16])}</time> {e(ev["text"])}</li>' for ev in state["events"][-8:][::-1])
    glossary = "".join(f"<dt>{e(t)}</dt><dd>{e(d)}</dd>" for t, d in GLOSSARY)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Machine Gnostics analysis</title>
<style>
:root{{--teal:#009688;--cyan:#00BCD4;--gold:#F3B53A;--deep:#144C62;--ink:#1d2a30;--muted:#5f7177;--line:#dde7ea;--bg:#f6f9fa}}
*{{box-sizing:border-box}}body{{margin:0;font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif;color:var(--ink);background:var(--bg)}}
header{{display:flex;gap:16px;align-items:center;padding:20px 28px;background:#fff;border-bottom:3px solid var(--teal)}}
header img{{width:56px;height:56px}}h1,h2{{font-family:'Space Grotesk',system-ui,sans-serif;color:var(--deep);margin:0}}
h1{{font-size:22px}}h2{{font-size:17px;margin-bottom:10px}}header p{{margin:2px 0 0;color:var(--muted)}}
main{{max-width:1100px;margin:0 auto;padding:20px 28px;display:grid;gap:16px}}
section{{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px 20px}}
.ask{{border:2px solid var(--gold);background:#fffaf0}}.ask .q{{font-weight:600;font-size:16px}}.ask em{{color:var(--teal);font-style:normal;font-size:12px;border:1px solid var(--teal);border-radius:9px;padding:0 6px;margin-left:6px}}
.how,.muted{{color:var(--muted);font-size:13px}}.next{{border-left:5px solid var(--cyan)}}.verdict{{border-left:5px solid var(--teal)}}
ol.map{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(5,1fr);gap:10px}}
ol.map li{{border:1px solid var(--line);border-radius:8px;padding:10px;position:relative}}ol.map b{{display:block;font-size:14px}}
ol.map small{{font-size:12px;font-weight:600}}ol.map p{{margin:4px 0 0;font-size:12px;color:var(--muted)}}
.dot{{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;font-size:12px;font-weight:700;margin-bottom:4px;background:#e6eef0;color:var(--muted)}}
.s-done .dot{{background:var(--teal);color:#fff}}.s-done small{{color:var(--teal)}}
.s-active .dot{{background:var(--cyan);color:#fff}}.s-active small{{color:#00838f}}
.s-waiting .dot{{background:var(--gold);color:#fff}}.s-waiting small{{color:#a86f00}}
.s-failed .dot{{background:#c62828;color:#fff}}.s-failed small{{color:#c62828}}
.s-skipped{{opacity:.55;border-style:dashed!important}}.s-pending small{{color:var(--muted)}}
li.now{{border:2px solid var(--deep)!important;box-shadow:0 2px 8px rgba(20,76,98,.15)}}
.big{{font-size:20px;font-weight:600;margin:0 0 8px}}.chips{{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px}}
.chips li{{background:#e0f2f1;border-radius:12px;padding:2px 10px;font-size:13px}}.warn{{color:#a86f00;font-weight:600}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line);white-space:nowrap}}
th{{color:var(--deep);font-size:12px;text-transform:uppercase;letter-spacing:.03em}}
.figs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}}figure{{margin:0}}figure img{{width:100%;border:1px solid var(--line);border-radius:6px}}
figcaption{{font-size:12px;color:var(--muted)}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
ul.log{{list-style:none;padding:0;margin:0;font-size:13px}}ul.log li{{padding:3px 0;border-bottom:1px dashed var(--line)}}time{{color:var(--muted);margin-right:6px}}
dl{{display:grid;grid-template-columns:220px 1fr;gap:6px 16px;margin:0;font-size:14px}}dt{{font-weight:600;color:var(--deep)}}dd{{margin:0}}
footer{{max-width:1100px;margin:0 auto;padding:0 28px 28px;font-size:12px;color:var(--muted)}}
@media(max-width:760px){{ol.map{{grid-template-columns:repeat(2,1fr)}}.two{{grid-template-columns:1fr}}dl{{grid-template-columns:1fr}}}}
</style></head><body>
<header>{f'<img src="{logo}" alt="">' if logo else ''}<div><h1>Machine Gnostics analysis</h1>
<p>{e(state["question"])}</p><p class="muted">machinegnostics {e(str(state["library_version"]))} · updated {e(dt.datetime.now(dt.timezone.utc).strftime("%d %b %Y, %H:%M UTC"))}</p></div></header>
<main>
{ask}{nxt}{verdict}
<section><h2>Where you are</h2><ol class="map">{steps}</ol></section>
{data}{results}{plots}
<div class="two"><section><h2>Your choices</h2>{"<ul>" + made + "</ul>" if made else '<p class="muted">No choices yet.</p>'}</section>
<section><h2>What has happened</h2><ul class="log">{log}</ul></section></div>
<section><h2>Words used here</h2><dl>{glossary}</dl></section>
</main>
<footer>This page shows the analysis state; answers are given in the chat. The plugin performs the analysis only: what the results mean for your process or decision is for a subject matter expert to judge.</footer>
</body></html>
"""


def cmd_html(a):
    state = load(a.state)
    audit_path = Path(a.audit) if a.audit else next(Path(a.state).resolve().parent.glob("**/audit.json"), None)
    audit = json.loads(audit_path.read_text()) if audit_path and audit_path.is_file() else None
    out = Path(a.out)
    out.write_text(render_html(state, audit, audit_path.parent if audit else None))
    print(f"wrote {out}")


def cmd_show(a):
    state = load(a.state)
    state["_path"] = str(Path(a.state).resolve())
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
    s = sub.add_parser("html", help="write the dashboard: one self-contained HTML page")
    s.add_argument("--state", required=True); s.add_argument("--audit", help="audit.json (default: found next to the state)")
    s.add_argument("--out", default="dashboard.html"); s.set_defaults(f=cmd_html)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
