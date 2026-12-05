# Herrera Capital Research

**Demetrio Herrera · CS4680 Assignment 5**

A fictional one-person hedge fund research desk. The founder asks the CIO for a premarket committee memo on a synthetic overnight Nasdaq-100 (NQ) and S&P 500 (ES) futures session. The assignment borrows from Demetrio’s Herrera OS overnight recap workflow and his study of session ranges, liquidity sweeps and reclaims. The project uses a fictional tape and does not connect to a brokerage.

## Team and handoffs

| Role | Tool | Writes |
|---|---|---|
| CIO and coordinator | Codex | Three task files, final memo, comparison |
| Market research analyst | Claude Code | Overnight range analysis, conditional scenarios, revision |
| Portfolio risk analyst | Codex | Position-sizing draft and revision |
| Independent reviewer | Claude Code | First review with requested changes, then recheck |

The founder writes only to the CIO via [inputs/request.md](inputs/request.md). All four roles have individual instructions in [roles](roles). Each pane reads dependencies from a common run directory and writes its own outputs atomically. The appearance of an output marks that stage done. The reviewer sends back findings and requires a worked $80 remaining-capacity scenario. Both revised notes go through a recheck before the CIO writes the memo. Codex then takes the original request, tape and controls in one call for the baseline, without role instructions or team outputs. The CIO evaluates both. Model choice and token budgets differ across the workflows, so this comparison is descriptive.

## 1. Install and sign in on macOS

In Terminal with Homebrew and npm available:

```sh
brew install herdr gh
brew install --cask claude-code
npm install -g @openai/codex
python3 --version
codex
```

Use Python 3.9 or newer. In Codex, select **Sign in with ChatGPT** and finish the browser sign-in. Exit the interactive session with Ctrl+C. Run `claude`, sign in with an account that includes Claude Code, then exit with Ctrl+C. Claude Code requires its own eligible Claude subscription or separately billed Anthropic API access. Your OpenAI API balance cannot pay for Claude calls.

## 2. Run the team in Herdr

1. In Terminal, type `cd ` and drag the extracted project folder into Terminal, then press Return. Run `herdr`.
2. Right-click a pane and split it. Repeat until you have four panes in a single Herdr workspace. Confirm each pane is in the extracted folder with `pwd`.
3. Run one command in each pane. The order is flexible. Use the same run ID in all four. If you ran an earlier version of this project, choose a fresh ID such as `claude1` to avoid reusing earlier outputs.

| Pane | Command |
|---|---|
| CIO | `python3 workflow.py coordinator demo1` |
| Research | `python3 workflow.py research demo1` |
| Risk | `python3 workflow.py risk demo1` |
| Review | `python3 workflow.py reviewer demo1` |

4. Watch stage-completion lines in the panes. Open `runs/demo1/comparison.md` once the CIO finishes. Read it alongside the original drafts, reviewer findings and final versions before recording the comparison.
5. If a pane fails due to sign-in or a timeout, correct the cause and rerun that pane's command. Completed stages are reused. If the reviewer returns `CHANGES_REQUIRED`, preserve that run and inspect the findings. Add the requested criteria to the relevant role instruction file and use a fresh ID in all four panes for a clean rerun.

For a baseline-only run, use `python3 workflow.py baseline demo1` when the CIO is idle; the CIO normally makes that baseline automatically.

### Arithmetic checkpoints

These values are independently computed from the input fixture. Use them to spot errors in either model output.

| Contract | Sampled high at 04:45 | Sampled low at 02:00 | Range | Last minus open |
|---|---:|---:|---:|---:|
| NQ | 21,155 | 21,070 | 85 | +40 |
| ES | 6,012 | 5,992 | 20 | +9 |

An illustrative 6-point NQ stop risks $130 per contract with the allowance, so the $250 cap allows one contract. An illustrative 2-point ES stop risks $110 per contract, allowing two. If only $80 of daily capacity remains, both examples allow zero. The fictional entry blackout covers 06:25 through 06:35 PT inclusive.

## 3. Record your 1–2 minute demo

| Time | Show and describe |
|---|---|
| 0:00–0:15 | Introduce yourself, the hedge fund simulation, and the founder request. |
| 0:15–0:40 | Show the four Herdr panes, two tool names, task files, and completion messages. |
| 0:40–1:05 | Show the reviewer’s request and the revised risk note. Point to the $80 example and the recheck verdict. |
| 1:05–1:30 | Switch between the final team memo and single-prompt baseline. Name one specific win for each if the outputs support it. Mention the extra coordination time and model differences. |

Use a completed run for the walkthrough so the video fits the time limit. Upload your recording as **Unlisted** on YouTube and copy the watch URL.

## 4. Publish and submit

In Terminal from this folder, after checking the generated files for anything private:

```sh
mkdir -p demo-evidence
cp runs/demo1/*.md demo-evidence/
gh auth login
git init -b main
git add .gitignore README.md workflow.py inputs roles demo-evidence
git commit -m "Build Herrera Capital Research for CS4680"
gh repo create herrera-capital-research --public --source=. --push
gh repo view --web
```

Use the actual completed run ID in place of `demo1` if you changed it. The publish command makes the repository public so your instructor can open it. If you prefer a private repository, use `--private` and grant the instructor access. If Git requests an author identity, set `git config user.name "Demetrio Herrera"` and `git config user.email "YOUR_GITHUB_NOREPLY_EMAIL"` from this folder, then retry the commit.

Submit both the GitHub URL and demo video URL in the [assignment Google Form](https://forms.gle/nMHp5owwYidszwt58). Check Canvas for the due date.

Setup references: [Herdr](https://herdr.dev/tui/docs/install/) · [Codex](https://github.com/openai/codex) · [Claude Code](https://code.claude.com/docs/en/overview) · [GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)
