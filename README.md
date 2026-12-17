<p align="center"><img src=".claude-plugin/icon.png" width="120" alt="Machine Gnostics logo"></p>

# Machine Gnostics for Claude

**Robust analysis of small data, by asking Claude.** Attach a file, pick an option, and Claude runs the [`machinegnostics`](https://github.com/MachineGnostics/machinegnostics) library on your readings. It shows you what the gnostic lens says beside the classical statistics, in plain language. The numbers come from a script you can run again yourself.

[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-blue.svg)](LICENSE)
![Library](https://img.shields.io/badge/machinegnostics-latest%20(tested%200.0.8)-009688)
![Version](https://img.shields.io/badge/plugin-0.2.0-144C62)

---

## Why Machine Gnostics

Statistics works best with many readings that follow a known distribution. Real projects often have **10, 20 or 40 readings**, with one or two that do not fit. In that case a single bad reading can move a mean or tip a slope. Machine Gnostics, built on Pavel Kovanic's *Mathematical Gnostics*, takes a different view:

- **It assumes no distribution.** The distribution functions are learned from the readings.
- **Nothing is deleted.** Each reading gets a weight or fidelity that says how well it fits. Readings that do not fit count less.
- **The bounds come from the data,** not from a chosen significance level.
- **It works on small samples,** where classical intervals get wide or fragile.

This plugin puts that method one message away, and always reports it **beside** the classical answer, never in place of it.

## Install

The repository link is all you need: **`https://github.com/nirmalparmarphd/machinegnostics-claude`**, or its short form `nirmalparmarphd/machinegnostics-claude`. Paste it in one of the places below. Pasting it into an ordinary chat message does not install anything.

### Claude app: claude.ai, desktop chat or Cowork

1. Open **[claude.ai/customize/plugins](https://claude.ai/customize/plugins)** (in the desktop app: **Customize → Plugins**).
2. Click **Add → Add marketplace** and paste the repository link.
3. Install **machinegnostics** from the list.

**Or upload it as a file:** on the repository page click **Code → Download ZIP**, then in **Customize → Plugins** choose **Add → Upload plugin** and pick the zip.

### Claude Code: terminal or IDE

Paste the link into one of these, inside a Claude Code session:

```
/plugin install https://github.com/nirmalparmarphd/machinegnostics-claude
```

That single command needs Claude Code 2.1.337 or later. On any version, use the two-step form:

```
/plugin marketplace add nirmalparmarphd/machinegnostics-claude
/plugin install machinegnostics@machinegnostics
```

Or type `/plugin`, open **Marketplaces**, add the link, and install **machinegnostics** from **Discover**.

From a shell instead of a session:

```
claude plugin marketplace add nirmalparmarphd/machinegnostics-claude
claude plugin install machinegnostics@machinegnostics --scope user
```

### Claude desktop app: Code tab

Add the marketplace once from Claude Code (above). Then, in the Code tab, click **+** next to the prompt box, then **Add plugins**, and install **machinegnostics**. A plugin installed for your user in Claude Code also appears here.

### For a project or a team (Claude Code)

To offer the plugin to everyone who works in a repository, add this to the repository's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "machinegnostics": {
      "source": { "source": "github", "repo": "nirmalparmarphd/machinegnostics-claude" }
    }
  },
  "enabledPlugins": {
    "machinegnostics@machinegnostics": true
  }
}
```

Each person accepts the trust prompt when they open the project, then runs `claude plugin install machinegnostics@machinegnostics --scope project` once.

### Try it without installing (Claude Code)

```
git clone https://github.com/nirmalparmarphd/machinegnostics-claude
claude --plugin-dir ./machinegnostics-claude
```

The plugin is loaded for that session only.

### First use

On first use Claude installs the latest `machinegnostics` release (with `matplotlib`) and runs a short self-test. It tells you what it will install before it installs it.

### Updates

- **Claude app:** updates arrive through the marketplace you added.
- **Claude Code:** run `/plugin marketplace update machinegnostics`, then `/reload-plugins`. To update automatically, open `/plugin` → **Marketplaces** → **machinegnostics**, and turn on auto-update.

### Uninstall

In the Claude app, remove it in **Customize → Plugins**. In Claude Code, run `/plugin uninstall machinegnostics@machinegnostics`.

## Your first five minutes

Say *"Machine Gnostics"* or ask about your data, and Claude offers four choices:

| Choice | What happens |
|---|---|
| **1. Quick look at my data** (recommended) | Attach a CSV and answer one question: which column holds the readings, and which identifies the process. You get the typical value, the intervals, whether the readings form one process, a plot and a plain-language summary. |
| **2. Full analysis with a report** | The complete path: data checks, exploration, models if you need them, an independent verification, and a Word, PDF or HTML report with the script that reproduces it. |
| **3. Learn with a demo from the book labs** | Claude runs a lab from *Machine Gnostics: Small Data, Big Impact*, compares it with the book's printed output, and explains it. |
| **4. Compare gnostic with statistics** | Both lenses on the same data, with an agreement tolerance you set before seeing any result. |

In the Claude app the choices are buttons. In Claude Code you reply with a number.

**A dashboard follows along.** From the first results on, Claude keeps one page up to date: the question waiting for your answer, a map of the ten stages with what each one does, your data, the results so far, the plots, your choices, and a glossary of every term. In the Claude app it opens beside the chat. In Claude Code it is `dashboard.html`, which Claude offers to open in your browser. You still answer in the chat.

## What a quick look gives you

A real example: thermal resistance of a pulsating heat pipe at four mounting angles (40 W, 350 K; data from the [heat pipe repository](https://github.com/nirmalparmarphd/machinegnostics-clphp), the case study of chapter 27 of the book labs).

| Angle | Readings | Mean [95% CI of the mean] | Z0 (gnostic) | Typical data interval | One process? |
|---|---|---|---|---|---|
| 0° | 14 | 1.156 [1.152, 1.161] | 1.158 | 1.149 – 1.165 | yes |
| 30° | 17 | 1.129 [1.126, 1.133] | 1.130 | 1.125 – 1.135 | yes |
| 60° | 18 | 1.127 [1.119, 1.134] | 1.134 | 1.120 – 1.142 | yes |
| 90° | 40 | 1.047 [1.035, 1.059] | 1.059 | 1.033 – 1.070 | yes, but two peaks |

<p align="center"><img src="docs/heatpipe-90deg-errorbar.png" width="520" alt="Error-bar plot at 90 degrees: the classical mean and 95% confidence interval beside the gnostic Z0, tolerance interval and typical data interval"></p>

At 90° a few low readings pull the mean down to 1.047. Z0, the gnostic typical value, stays at 1.059. The local density also shows **two states**, at about 1.00 and 1.06 K/W. Claude flags this as a question for you to answer before going further, because only someone who knows the rig can say whether it is two operating regimes. Every number above comes from `audit.py`, and matches the book lab to three decimals.

## What the plugin can do

| Skill | Use it for |
|---|---|
| `machine-gnostics` | The entry point. It routes your request and runs the stages in order: setup, question, intake, cleaning, exploration, split, model, test, verification, report. |
| `gnostic-setup` | Installs the library and checks it. It also checks that the library still behaves the way the plugin expects. |
| `gnostic-audit` | One process or several (homogeneity), constant or changing spread (scedasticity), unusual readings, and the gnostic interval pair beside the classical CI. |
| `gnostic-ml` | Gnostic regression, classification, decision trees, random forests, boosting, clustering and forecasting, each beside its standard counterpart on the same split. |
| `gnostic-comparison` | Where the two lenses agree and where they differ, and which readings cause the difference. |
| `gnostic-plots` | The library's own plots, and the error-bar comparison, each with a plain-language reading guide. |
| `gnostic-report` | A report in Word, PDF or HTML, with the scripts that reproduce every number. |
| `gnostic-verify` + `gnostic-verifier` agent | An independent check, before release, that every number traces to a run. |
| `gnostic-fundamentals` | Plain-language explanations of EGDF, ELDF, Z0, fidelity, the scale parameter and the intervals. |

**Ground rules the plugin keeps:**
- Every number comes from a run.
- No reading is removed without your written choice.
- Every fit uses the automatic scale (`S='auto'`) unless you ask for another.
- The library version and every setting are recorded.
- Every report ends with a scope note.

## Reproduce any result yourself

Every full analysis comes with the Python scripts that produced its numbers, with the exact command line written at the top. Run them on your own machine, without Claude, to check or repeat the analysis:

```bash
pip install machinegnostics matplotlib pandas scipy scikit-learn
python analysis_heatpipe.py --data heatpipe.csv --column "TR[K/W]" --group alpha --out audit_out
```

## Always on the latest library

The plugin installs the latest `machinegnostics` release. Each time it starts, it checks that the library still behaves the way the plugin expects. If a new release changes something, Claude tests the new behaviour, follows it, and tells you what changed. The plugin was tested on version 0.0.8.

## Learn with the book labs

Every chapter of *Machine Gnostics: Small Data, Big Impact* by Nirmal Parmar has a runnable lab and a Colab notebook in **[machinegnostics-book-lab](https://github.com/nirmalparmarphd/machinegnostics-book-lab)**. The plugin's demos and model recipes come from these labs:

- **Chapter 1:** when averages lie
- **Chapter 9:** gnostic data tests
- **Chapter 13:** regression
- **Chapters 15–16:** trees, clustering and forecasting
- **Chapter 27:** the heat pipe case study

## What the plugin installs and downloads

- **Python packages, with your go-ahead:** `machinegnostics` and `matplotlib` on first use. The scripts also use `numpy`, `pandas`, `scipy` and `scikit-learn`. Large packages such as PyTorch are never installed without asking, every time.
- **Demos only:** the lab script and its expected output from [machinegnostics-book-lab](https://github.com/nirmalparmarphd/machinegnostics-book-lab). The chapter 27 demo also fetches its data from the [heat pipe repository](https://github.com/nirmalparmarphd/machinegnostics-clphp).
- **Nothing else.** Your data is not sent anywhere by the plugin. The scripts run where Claude runs: in your Claude session, or on your machine in Claude Code.

## Requirements

- Python 3.9 or newer (3.11 recommended).
- `machinegnostics` with `matplotlib`. Claude installs both.
- For the scripts: `numpy`, `pandas`, `scipy`, `scikit-learn`.
- Optional, for Word and PDF reports: `pandoc` and LibreOffice. Without them, Claude uses its own document tools or delivers HTML.
- Deep learning, MLflow deployment and monitoring are outside version 0.1.

## Scope

This plugin performs the analysis only. It computes gnostic and statistical results from the data you supply. What those results mean for your process, product or decision is for a subject matter expert to judge. The plugin does not replace domain expertise or professional review, particularly in medicine, engineering, finance and other regulated fields.

In claude.ai and desktop chat the final check runs as a separate pass in the same conversation. In Claude Code it runs as a separate agent that never sees the working notes. Either way, every number is re-computed from your data before the report is delivered.

## Resources and contact

- Documentation: https://docs.machinegnostics.com
- Library: https://github.com/MachineGnostics/machinegnostics
- Website: https://www.machinegnostics.com
- Questions the plugin does not cover: info@machinegnostics.com

## Licence

GPL-3.0-only, the same licence as the Machine Gnostics library. See [LICENSE](LICENSE).
