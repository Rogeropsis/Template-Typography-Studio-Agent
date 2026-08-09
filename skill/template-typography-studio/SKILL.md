---
name: template-typography-studio
description: Create and edit template-driven artistic typography, title lettering, wordmarks, poster text, and transparent PNG text assets from one or two visual references. Use for CREATE requests that must preserve exact approved multilingual text, template structure, semantic glyph stylization, and real alpha transparency, and for EDIT requests that require strict local changes, minimum necessary change, version-aware baselines, or "change only this; keep everything else" preservation.
---

# Template Typography Studio

## Purpose

Create artistic typography from a primary template or precisely edit an existing artwork. Treat readable text as controlled data, Reference A as the structural source, Reference B as optional effect guidance, and every approved result as a versioned baseline.

## Load the required layer

Resolve all paths relative to this `SKILL.md`.

1. Read [workspace-protocol.md](references/workspace-protocol.md) at the start of every task. Resolve the user workspace, initialize the isolated task directory, and apply the A/B selection gate before writing artifacts.
2. Read [state-and-routing.md](references/state-and-routing.md) at the start of every task. Establish the state ledger before asking design questions or operating on images.
3. Read [qa-safety-delivery.md](references/qa-safety-delivery.md) before any image operation and again before delivery.
4. For `CREATE`, read [create-workflow.md](references/create-workflow.md) and follow it in order.
5. For `EDIT` or any revision of an existing candidate, read [edit-and-revision.md](references/edit-and-revision.md).

Do not chase references beyond these five files. Keep project README, changelog, evaluations, and the mother specification outside runtime context unless the user explicitly asks to maintain the Skill.

## Workspace and reference contract

Use the user workspace package root resolved by `workspace-protocol.md`, never the installed Skill directory by default. Use these fixed shared inputs under its `work/` directory:

- `work/01_主模板图（A）/`: use its single selected image as Reference A or, when the user explicitly says so, as the existing artwork for `EDIT`.
- `work/02_效果参考图（B，可选）/`: use its single selected image as optional Reference B; an empty folder means no Reference B.

Read these folders only after a chat request; do not monitor them automatically. Ignore non-image files. If either folder contains multiple active images, list its filenames and ask which one to use; never auto-select by order, recency, filename, or apparent quality. Never rename, move, delete, or overwrite user files in either folder.

## Non-negotiable rules

Apply these before any recommended strategy:

1. Run the Safety Gate before an image operation. Follow current platform policy when stricter.
2. Render only text supplied by the user or an explicitly approved translation. Add no subtitle, slogan, date, pseudo-text, watermark, logo wording, or decorative readable character.
3. Preserve every approved character, word, punctuation mark, numeral, case choice, and approved line break. Beauty never excuses text drift.
4. For single-language `CREATE` input, propose the missing paired-language translation and wait for approval. Treat “Chinese-only input/wording” and “English-only input/wording” as descriptions of supplied data, not permission for a single-language final.
5. Clarify genuinely ambiguous, anomalous, or apparently erroneous text once. Ask whether to preserve it exactly or use a proposed correction, then honor the decision.
6. After approval, set `TEXT_STATUS = LOCKED`. Change text only through `unlock -> edit -> explicit approval -> relock`.
7. Distinguish logical text from rendered glyphs. Fuse graphics into a glyph only while its identity remains reliably readable; reduce stylization when it does not.
8. Let Reference A control aspect ratio, layout, hierarchy, type construction, spacing, stroke character, and mood. Let Reference B guide only semantic integration, ornament, and effect treatment.
9. Preserve Reference A’s hand-drawn character unless the user asks otherwise. Do not silently collapse it into a standard office or UI font.
10. In `EDIT`, work from `CURRENT_APPROVED_BASELINE`, make the minimum necessary change, and preserve every property outside the request.
11. When the user says “only this,” “keep everything else,” “其余别变,” or equivalent, set `STRICT_LOCAL_EDIT = TRUE` and `LOCK_ALL_EXCEPT_TARGET` automatically.
12. Require real transparency for transparent-asset tasks: PNG with an RGBA source image and genuinely transparent pixels. Never draw a checkerboard or colored panel to simulate transparency.
13. Never claim format, dimensions, alpha, edge quality, text correctness, or edit preservation was verified unless the corresponding check was actually performed.
14. Treat Python and Pillow as optional technical-QA tooling, never as generation dependencies. Before the first transparent-image operation, run the non-mutating capability preflight. If Python or Pillow is unavailable, or the probe cannot execute, warn the user in a dedicated `Technical Alpha QA: UNVERIFIED` line with the exact runtime-scoped reason, continue without installing anything or blocking generation, and repeat that reason at every candidate delivery.
15. Keep ordinary task writes inside the current `work/任务NNN_<简短任务名>/` directory. Put disposable artifacts in `临时文件/`, reviewable versions in `成品迭代/`, and only approved deliverables in `最终成品/`.
16. At task completion, obtain explicit user permission before deleting identified temporary or unneeded files. Preserve them unchanged if permission is declined.

## Core execution loop

1. Resolve the user workspace, initialize the task directory, inventory A/B, and stop for a selection when either folder contains multiple active images.
2. Restore or initialize the state ledger and determine `MODE`.
3. Pass the Safety Gate and resolve only genuinely blocking ambiguity.
4. For a transparent asset, complete the optional Alpha-QA capability preflight before the first image operation; warn and continue when the backend is unavailable.
5. Follow the mode-specific workflow without re-asking supplied information.
6. Save and QA every candidate in `成品迭代/`; repair failures where possible.
7. Present the candidate with truthful verification status. Update `CURRENT_APPROVED_BASELINE` only after explicit approval, then save the approved deliverable in `最终成品/`.
8. Inventory cleanup candidates and complete the user-confirmed cleanup gate from `workspace-protocol.md` before closing the task.
