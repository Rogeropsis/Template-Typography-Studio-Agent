# Workspace Protocol

Apply this protocol before state initialization or image work.

## Resolve the package root

1. Find the unique user workspace directory named `template-typography-studio-agent` that contains `skill/template-typography-studio/SKILL.md`.
2. Prefer that workspace project over the installed Skill copy. Never use the Skill installation directory as the task-output location merely because this file is loaded from there.
3. If no unique workspace package root can be resolved, ask one concise path question before writing files.

Set these fixed paths:

```yaml
AGENT_PACKAGE_ROOT: <resolved user workspace package root>
WORK_ROOT: <AGENT_PACKAGE_ROOT>/work
REFERENCE_A_FOLDER: <WORK_ROOT>/01_主模板图（A）
REFERENCE_B_FOLDER: <WORK_ROOT>/02_效果参考图（B，可选）
```

## Protect the Agent

For ordinary CREATE, EDIT, analysis, or delivery work, modify only `WORK_ROOT`. Treat these package paths as protected:

- `docs/`
- `skill/`
- `validation/`
- `CHANGELOG.md`
- `README.md`
- `requirements.txt`
- `AGENTS.md`

Modify a protected path only when the user explicitly requests a direct Agent change. Even then, keep scratch and validation artifacts in the current task directory.

## Initialize one task directory

Before creating task artifacts, create the next isolated directory:

```text
work/任务NNN_<简短任务名>/
├── 临时文件/
├── 成品迭代/
└── 最终成品/
```

Use `scripts/init_task_workspace.py --root <AGENT_PACKAGE_ROOT> --name <简短任务名> --json` when a Python interpreter is already available. If Python is unavailable, create the same directories with available filesystem tools; do not install Python or block the task.

Route artifacts strictly:

- disposable masks, crops, probes, logs, render intermediates, and evaluation fixtures -> `临时文件/`;
- every user-reviewable preview or versioned candidate -> `成品迭代/`;
- only an explicitly approved deliverable -> `最终成品/`.

Never leave task artifacts loose in `AGENT_PACKAGE_ROOT` or `WORK_ROOT`.

## Resolve strict A/B inputs

Enumerate supported image files in both shared reference folders before any image operation. Ignore non-image files.

- A empty: ask for Reference A.
- A contains one image: use it unless the user explicitly supplied another A.
- A contains multiple images: list filenames and ask which single image to use. Do not infer from filename, timestamp, ordering, or quality.
- B empty: set `REFERENCE_B = null`.
- B contains one image: use it unless the user explicitly declines B.
- B contains multiple images: list filenames and ask which single image to use or whether to omit B. Do not select silently.
- Both contain multiple images: combine the A and B choices into one concise question.

Never rename, move, overwrite, or delete A/B files without an explicit file-operation request from the user.

## Complete the cleanup gate

After the final deliverable is saved:

1. Inventory exact cleanup candidates. Include contents of `临时文件/` and only those iterations the user has explicitly made unnecessary.
2. Exclude A/B inputs, approved finals, the current baseline, and protected Agent files.
3. If candidates exist, ask whether they may be deleted directly. Do not delete before an affirmative answer.
4. On approval, resolve and verify each target is inside the current task directory, delete only the listed items, confirm their absence, and close the task.
5. On refusal, leave all candidates unchanged and close the task.
6. If there are no candidates, state that no cleanup is needed and close the task.

