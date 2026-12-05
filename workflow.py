#!/usr/bin/env python3
"""File handoffs for four roles, each launched in its own Herdr pane."""
import argparse
from pathlib import Path
import json
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parent
ROLES = ("coordinator", "research", "risk", "reviewer")
TASK_ROLES = ROLES[1:]


def read(path):
    return path.read_text(encoding="utf-8").strip()


def save(path, content):
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as stream:
        stream.write(content.strip() + "\n")
    Path(stream.name).replace(path)
    print(f"Done · {path.relative_to(ROOT)}", flush=True)


def wait_for(*paths):
    print("Waiting for " + ", ".join(path.name for path in paths), flush=True)
    deadline = time.monotonic() + 900
    while not all(path.is_file() for path in paths):
        if time.monotonic() >= deadline:
            missing = ", ".join(path.name for path in paths if not path.is_file())
            raise RuntimeError(f"Timed out waiting for {missing}. Check the producing pane.")
        time.sleep(1)
    return [f"--- {path.name} ---\n{read(path)}" for path in paths]


def ask(engine, *parts):
    prompt = "\n\n".join(parts) + "\n\nUse only supplied text. Answer directly without tools or file edits."
    print(f"Working · {engine}", flush=True)
    if engine == "codex":
        with tempfile.TemporaryDirectory() as directory:
            result = Path(directory) / "answer"
            subprocess.run(
                ["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only",
                 "--output-last-message", str(result), "-"],
                cwd=directory, input=prompt, text=True, stdout=subprocess.DEVNULL,
                check=True, timeout=240,
            )
            answer = read(result)
    else:
        with tempfile.TemporaryDirectory() as directory:
            process = subprocess.run(
                ["claude", "-p", "--tools", "", "--output-format", "text"],
                cwd=directory, input=prompt, text=True, stdout=subprocess.PIPE,
                check=True, timeout=240,
            )
            answer = process.stdout.strip()
    if not answer:
        raise RuntimeError(f"{engine} returned an empty response.")
    return answer


def run(role, directory):
    tasks = {name: directory / f"task-{name}.md" for name in TASK_ROLES}
    research = directory / "research-draft.md"
    risk = directory / "risk-draft.md"
    review = directory / "review-round-1.md"
    revised = directory / "risk-revised.md"
    research_revised = directory / "research-revised.md"
    recheck = directory / "review-round-2.md"
    final = directory / "team-memo.md"
    baseline = directory / "baseline.md"
    request = read(ROOT / "inputs/request.md")
    evidence = "\n\n".join(
        f"--- {name} ---\n{read(ROOT / 'inputs' / name)}"
        for name in ("tape.csv", "controls.md")
    )
    if role == "baseline":
        save(baseline, ask("codex", request, evidence))
        return

    instructions = read(ROOT / "roles" / f"{role}.md")
    engine = "claude" if role in ("research", "reviewer") else "codex"

    def work(action, *materials):
        return ask(engine, instructions, request, evidence, action, *materials)

    if role == "coordinator":
        if not all(path.exists() for path in tasks.values()):
            plan = work(
                'Write only a JSON object with string keys "research", "risk", and "reviewer". '
                'Each value is a concrete Markdown assignment with acceptance criteria. '
                'Review may return both drafts for corrections.'
            ).removeprefix("```json").removeprefix("```").removesuffix("```").strip()
            assignments = json.loads(plan)
            if set(assignments) != set(TASK_ROLES) or not all(
                isinstance(value, str) and value.strip() for value in assignments.values()
            ):
                raise RuntimeError("Coordinator must return three nonempty task descriptions.")
            for name, path in tasks.items():
                save(path, assignments[name])
        sources = wait_for(research_revised, revised, recheck)
        if read(recheck).splitlines()[0].strip() != "APPROVED":
            raise RuntimeError("Reviewer requested additional changes. See review-round-2.md.")
        if not final.exists():
            save(final, work("Write the final founder memo. Follow the 600-word limit.", *sources))
        if not baseline.exists():
            save(baseline, ask("codex", request, evidence))
        save(directory / "comparison.md", work(
            "Compare both memos against the same request. Give an evidence table for arithmetic, "
            "scenario and risk controls, auditability, and clarity. Use specific quotes or values "
            "and include one strength of each where supported. Discuss latency qualitatively and state "
            "that mixed models and extra inference confound this one-run comparison.",
            *wait_for(final, baseline, review, recheck),
        ))
    elif role in ("research", "risk"):
        draft, revision = (research, research_revised) if role == "research" else (risk, revised)
        task = wait_for(tasks[role])
        if not draft.exists():
            save(draft, work("Write your first draft.", *task))
        if not revision.exists():
            save(revision, work(
                "Return your complete revised deliverable and briefly identify changes made. "
                "Address the feedback for your role. Preserve verified facts and acknowledge "
                "when no role-specific changes were requested.",
                *task, *wait_for(draft, review),
            ))
    else:
        task = wait_for(tasks[role])
        if not review.exists():
            save(review, work(
                "Review both drafts. Give actionable feedback under Research and Risk headings. "
                "Require the Risk role to add the $80 remaining-budget example in its revision.",
                *task, *wait_for(research, risk),
            ))
        if not recheck.exists():
            save(recheck, work(
                "Recheck both revisions. First line must be exactly APPROVED or CHANGES_REQUIRED.",
                *task, *wait_for(review, research_revised, revised),
            ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role", choices=(*ROLES, "baseline"))
    parser.add_argument("run_id", help="Shared run name, for example demo1")
    args = parser.parse_args()
    if not args.run_id or not all(c.isascii() and (c.isalnum() or c in "_-") for c in args.run_id):
        parser.error("Run ID must contain only ASCII letters, digits, underscores or hyphens.")
    directory = ROOT / "runs" / args.run_id
    directory.mkdir(parents=True, exist_ok=True)
    try:
        run(args.role, directory)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"{args.role}: {exc}\n")


if __name__ == "__main__":
    main()
