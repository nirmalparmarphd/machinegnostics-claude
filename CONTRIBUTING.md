# Maintaining the plugin

## Branches

- `dev`: all work happens here.
- `main`: what users install. Update it only by a pull request from `dev`, using **Create a merge commit** (not squash), so `dev` and `main` stay in step.

```
git checkout dev && git pull
# change, commit
git push            # then open a pull request dev -> main to release
```

## Before a release

1. Raise `version` in `.claude-plugin/plugin.json` and in `.claude-plugin/marketplace.json`.
2. Validate: `claude plugin validate .`
3. Run the local checks (kept out of the repository, in `tests/`) with a Python that has the library installed:
   - `python tests/test_audit_ch27.py`: `audit.py` reproduces the chapter 27 lab.
   - `python tests/test_labs.py`: the demo and recipe labs still print the book's output.
4. Run `skills/gnostic-setup/scripts/verify.py`. A `CHANGED` line means a library release changed a behaviour a skill relies on: update the rule it names.
5. Try the plugin from the branch: `claude --plugin-dir .`, then a quick look and a demo.

## After each library release

Re-run steps 3 and 4. The plugin installs the latest library, so these checks are how a change in the library is caught.

## Layout

```
.claude-plugin/   plugin.json, marketplace.json, icon.png
skills/           nine skills; scripts in skills/*/scripts
agents/           gnostic-verifier
docs/             README figure
```

## Listing in Anthropic's plugin directory

Users can already install from this repository's marketplace. A directory listing makes the plugin findable without it.

1. Merge `dev` into `main`; the directory tracks the default branch unless another is named.
2. Open https://claude.ai/directory/manage (needs a paid plan: Pro, Max, Team or Enterprise), then **Submit new → Plugin bundle**, and give the repository.
3. Run **Validate** in the portal; fix anything it reports. Pre-checks: `claude plugin validate .` passes, README of 40+ words, LICENSE present, no system files committed, files under 256 KiB, the README says what the plugin runs and fetches (pip installs, the book-lab downloads).
4. Anthropic reviews before listing; some versions go to a human reviewer. Review time is not fixed.
5. Each new version is validated and scanned again. Raise `version` in both manifests for every release, or users keep the old one.

Docs: https://claude.com/docs/plugins/submit.md, https://claude.com/docs/plugins/pre-submission-checklist.md
