# Template Typography Studio workspace rules

## Mandatory work location

- Use this directory as `AGENT_PACKAGE_ROOT` for every task.
- For ordinary tasks, write only under `work/`. Do not change `docs/`, `skill/`, `validation/`, `CHANGELOG.md`, `README.md`, `requirements.txt`, or this `AGENTS.md` unless the user explicitly requests a direct Agent modification.
- Treat `work/01_主模板图（A）/` and `work/02_效果参考图（B，可选）/` as user-owned reference inputs. Never rename, move, overwrite, or delete their files unless the user explicitly requests that exact file operation.

## One isolated directory per task

- Before creating task artifacts, create `work/任务NNN_<简短任务名>/`, where `NNN` is the next unused three-digit number.
- Use `skill/template-typography-studio/scripts/init_task_workspace.py` when Python is available. If it is unavailable, create the same layout manually without installing anything.
- Create and use exactly these output classes inside the task directory:

```text
任务NNN_<简短任务名>/
├── 临时文件/
├── 成品迭代/
└── 最终成品/
```

- Put disposable crops, masks, probes, renders, logs, and forward-test fixtures in `临时文件/`.
- Put every user-reviewable preview and candidate version in `成品迭代/`; do not leave versions loose in `work/`.
- Put only explicitly approved final deliverables in `最终成品/`.
- Agent-maintenance tasks may edit the protected Agent files named above, but their temporary files and validation artifacts must still use the current task directory.

## Strict A/B selection

- Before an image operation, enumerate active image files in both shared A/B folders.
- Reference A must resolve to one image. If A contains more than one image, list the filenames and ask the user which one to use; never infer from filename, timestamp, order, or apparent quality.
- Reference B is optional only when its folder is empty or the user explicitly declines B. If B contains more than one image, list the filenames and ask which one to use (or whether to omit B); never select one silently.
- If both folders contain multiple images, combine both choices into one concise question.

## End-of-task cleanup gate

- After the final deliverable is saved, identify exact cleanup candidates, including `临时文件/` contents and any iterations the user has explicitly declared unnecessary.
- If cleanup candidates exist, ask whether they may be deleted directly. Do not delete them before an affirmative answer.
- On approval, verify every resolved target remains inside the current task directory, delete only the listed candidates, verify removal, and then close the task.
- If the user declines, preserve the files unchanged and close the task.
- Never include A/B inputs, approved finals, the current approved baseline, or protected Agent files in cleanup candidates.
- If no cleanup candidates exist, state that no cleanup is needed and close the task without a redundant deletion question.

