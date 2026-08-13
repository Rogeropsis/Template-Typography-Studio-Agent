# Template Typography Studio Agent

Template Typography Studio is a Codex Skill for creating and precisely editing template-led artistic typography. It keeps user-approved text exact, separates structural and effect references, isolates every task under `work/`, supports bilingual text locking and glyph previews, preserves approved baselines during local edits, and optionally verifies real PNG alpha properties without making Python a generation dependency.

The behavior source of truth is [the mother specification](docs/specification/mother-spec-v0.5.md). Change that specification first when changing product behavior, then synchronize the Skill and evaluations.

## What is included

- `AGENTS.md` — project-level persistent rules for protected Agent files, task isolation, A/B selection, output classification, and cleanup confirmation.
- `skill/template-typography-studio/SKILL.md` — concise runtime entry, hard rules, and reference router.
- `skill/template-typography-studio/agents/openai.yaml` — Codex UI metadata and starter prompt.
- `skill/template-typography-studio/references/workspace-protocol.md` — workspace discovery, protected zones, task folders, A/B selection, and cleanup gate.
- `skill/template-typography-studio/references/state-and-routing.md` — state ledger, input roles, priority, and mode routing.
- `skill/template-typography-studio/references/create-workflow.md` — text approval, design decisions, previews, generation, and CREATE versioning.
- `skill/template-typography-studio/references/edit-and-revision.md` — strict local editing, minimum necessary change, and revision recovery.
- `skill/template-typography-studio/references/qa-safety-delivery.md` — Safety Gate, Automatic QA, Alpha verification, and delivery contract.
- `skill/template-typography-studio/scripts/inspect_png_alpha.py` — optional conservative PNG/RGBA/alpha inspection.
- `skill/template-typography-studio/scripts/init_task_workspace.py` — dependency-free initializer for shared A/B folders and one classified task directory.
- `requirements.txt` — optional Pillow dependency for deterministic Alpha QA and post-processing; not required as the creative generation or editing backend.
- `validation/behavioral/evaluation-checklist.md` — twenty-four forward-evaluation cases covering state, locks, workspace isolation, A/B selection, cleanup, optional-QA fallback, revisions, and safety.
- `validation/unit/` — deterministic unit tests for the workspace initializer and alpha inspector.
- `CHANGELOG.md` — implementation-level release history.

Project documentation stays outside the installable Skill folder so loading the Skill does not consume context on README or maintenance material.

## Project layout

```text
template-typography-studio-agent/
├── AGENTS.md
├── README.md
├── CHANGELOG.md
├── requirements.txt
├── work/
│   ├── 01_主模板图（A）/
│   ├── 02_效果参考图（B，可选）/
│   └── 任务NNN_<简短任务名>/
│       ├── 临时文件/
│       ├── 成品迭代/
│       └── 最终成品/
├── docs/
│   └── specification/
│       └── mother-spec-v0.5.md
├── skill/
│   └── template-typography-studio/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       │   ├── workspace-protocol.md
│       │   ├── state-and-routing.md
│       │   ├── create-workflow.md
│       │   ├── edit-and-revision.md
│       │   └── qa-safety-delivery.md
│       └── scripts/
│           ├── init_task_workspace.py
│           └── inspect_png_alpha.py
└── validation/
    ├── behavioral/evaluation-checklist.md
    └── unit/
        ├── test_init_task_workspace.py
        └── test_inspect_png_alpha.py
```

## Mandatory task workspace

All normal task writes belong under `work/`; the Agent source and maintenance files remain unchanged unless the user explicitly requests a direct Agent modification. Reference A and optional Reference B are shared user-owned inputs under `work/01_主模板图（A）/` and `work/02_效果参考图（B，可选）/`.

Start each task in a new numbered directory:

```text
python skill/template-typography-studio/scripts/init_task_workspace.py --root . --name "任务简称" --json
```

If either A or B contains multiple images, the Agent must list those filenames and ask which one to use; it may not choose the first, newest, or visually preferred file. Candidate versions go to `成品迭代/`, approved results go to `最终成品/`, and disposable artifacts go to `临时文件/`.

At task completion, the Agent inventories discardable files and asks before deleting them. An affirmative answer triggers exact-path cleanup and verification; a refusal preserves the files and ends the task.

## Install and invoke

Copy `skill/template-typography-studio` into the configured Codex skills directory, restart or reload skill discovery, and invoke it as `$template-typography-studio`. The installed copy provides runtime behavior only; keep `work/` exclusively in the active user workspace and never copy task artifacts into the Skill installation directory.

Example CREATE request:

```text
Use $template-typography-studio. Treat the first image as Reference A and the second as Reference B. Create transparent bilingual title lettering for "直到大地变成橙子" / "Till the Lands Become an Orange". Core language: Chinese. Stylization: medium.
```

Before the first Glyph Preview or full-image generation, the Skill presents one consolidated brief checkpoint and waits for explicit approval. Formal CREATE artwork uses image generation or editing from the selected references and approved brief; local fonts, Pillow, SVG, and canvas are reserved for explicitly requested implementations, disclosed fallbacks, or deterministic technical post-processing.

Example EDIT request:

```text
Use $template-typography-studio on Revision-V2. Only make the upper-right star 15% smaller; keep everything else unchanged.
```

The Skill expects an image-generation/editing capability in the host environment. Strict local preservation depends on using an edit-capable operation such as a mask or crop-repair-reintegrate workflow; a fresh full-image generation is not an acceptable substitute.

## Optional technical alpha QA

The core Skill has no Python dependency. Before the first transparent-image operation, it checks whether a usable Python interpreter and Pillow are already available. It never installs them automatically and never blocks generation solely because they are absent.

If no usable Python interpreter is found in the current runtime environment, generation continues and the user must see a prominent notice before generation and again with every candidate result:

```text
Technical Alpha QA: UNVERIFIED — 未在当前运行环境中找到可用的 Python 解释器；生成将继续，但 PNG/RGBA/Alpha 文件属性无法进行确定性验证。
```

If Python is available but Pillow is missing, the same behavior applies with Pillow named as the reason. Visual review still runs, but it does not become a substitute for file-level Alpha verification.

If the host cannot execute the capability probe, the Skill reports `PROBE_ERROR / UNVERIFIED` rather than claiming Python is absent.

To enable deterministic Alpha QA, optionally install the recommended and tested Pillow 10+ dependency:

```text
python -m pip install -r requirements.txt
```

Inspect one or more outputs:

```text
python skill/template-typography-studio/scripts/inspect_png_alpha.py output.png --json
```

Exit code `0` means the file was decoded as PNG, its source mode was RGBA, it contained fully transparent pixels and visible pixels, and the canvas was not fully opaque. Exit code `1` means at least one required check failed.

The script deliberately does not claim to prove text accuracy, readability, template fidelity, absence of a baked visual checkerboard, or absence of color halos. Those require visual inspection and, for edits, comparison with the exact baseline.

## Validate

With the optional Python/Pillow QA environment available, run the deterministic inspector tests:

```text
python -m unittest discover -s validation/unit -v
```

Then follow [the evaluation checklist](validation/behavioral/evaluation-checklist.md) in fresh tasks. Keep raw prompts, state ledgers, responses, artifacts, and QA reports inside the active evaluation task directory while needed; apply the cleanup confirmation gate at task closeout.

## Maintenance rules

1. Keep `SKILL.md` as a short router and place detailed runtime procedures directly under `references/`.
2. Keep MUST-level behavior distinct from recommended design strategies.
3. Update the mother specification before changing product behavior.
4. Add or revise an evaluation case for every behavior change.
5. Test every change to the alpha-inspection script against synthetic fixtures and at least one real generated asset.
6. Never describe a visual judgment as technical verification.
7. Keep normal task artifacts under `work/任务NNN_<简短任务名>/` and never use the installed Skill directory as the task workspace.

This project is available under the [MIT License](LICENSE).
