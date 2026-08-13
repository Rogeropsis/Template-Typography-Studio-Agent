# EDIT and Revision Workflow

## EDIT workflow

1. Complete the workspace protocol, including the isolated task directory and strict per-folder A/B selection gate when the task uses those folders. Set the obvious current artwork or newest approved version as `CURRENT_APPROVED_BASELINE`; ask only if the target is genuinely ambiguous.
2. Parse the request into `TARGET`, `PROPERTY`, `DIRECTION`, and `PRESERVE`.
3. Classify the change as `LOCAL` or `GLOBAL`.
4. Detect “only this,” “keep everything else,” “其余别变,” or equivalent. Set `STRICT_LOCAL_EDIT = TRUE` and `LOCK_ALL_EXCEPT_TARGET` without asking.
5. Lock approved text, color, glyph construction, layout, ornament, and background unless the request names that property.
6. Before the first transparent-image operation, complete the optional Alpha-QA capability preflight and issue any required `UNVERIFIED` notice; then use a localized mask, crop-repair-reintegrate, or another edit-capable operation. Do not substitute fresh full-image generation for a local edit.
   Use programmatic operations only for deterministic technical edits such as color remapping, chroma-key removal, alpha reintegration, edge cleanup, cropping, resizing, or mask composition. For creative glyph changes such as "more lively," "closer to the sample," "less stiff," "more hand-drawn," or semantic fusion, use image editing/generation from the current baseline plus Reference A/B; do not solve those requests by swapping local fonts or redrawing with Pillow/SVG/canvas unless explicitly requested.
7. If a truly global request necessarily changes spacing or margins, state the smallest unavoidable dependency in one sentence and preserve everything else.
8. Execute from the current baseline, never Reference A or an earlier version.
9. Save the candidate under `成品迭代/`, compare it with the baseline outside the target, and run EDIT QA.
10. Present a candidate such as `Revision-V2`; promote it only after approval and place the approved deliverable under `最终成品/`.
11. Inventory temporary and explicitly unnecessary iteration files, then complete the user-confirmed cleanup gate from `workspace-protocol.md`.

If available tools cannot preserve an explicitly locked region, state that limitation before claiming strict local edit success. Prefer isolating and reintegrating the target over accepting global drift.

## Minimum Necessary Change

Change only the named property. For example, “make this point darker” must not also change its position, size, nearby glyphs, or other colors. Treat all unnamed properties as preserved.

## Revision protocol

1. Treat dissatisfaction as a repair request, not permission to restart.
2. When revising artwork within a CREATE task, reuse its approved `PRE_GENERATION_CHECKPOINT` when none of the brief fields changed. If feedback changes text, line breaks, A/B selection or roles, layout, hierarchy, colors, semantic elements, core language, stylization level, or transparency route, invalidate the checkpoint, present one compact updated brief, and wait for explicit approval before the next creative image operation.
3. Classify the issue internally as `TEXT`, `SEMANTICS`, `GLYPH`, `READABILITY`, `COLOR`, `LAYOUT`, `STROKE`, `ORNAMENT`, `COMPLEXITY`, `REFERENCE_SIMILARITY`, or `TECHNICAL_QUALITY`.
4. Translate ordinary feedback into operations:
   - “too stiff” -> reduce mechanical symmetry, add curves and hand-drawn rhythm;
   - “too busy” -> remove elements, lower strength, reduce small decoration;
   - “too ordinary” -> restore distinctive template strokes and controlled semantic integration;
   - “doesn’t look like a character” -> restore recognition anchors and reduce substitution.
5. Ask internally: “What was not requested to change?” Lock it before editing.
6. After roughly two failed attempts on the same component, isolate it, repair it, verify it, and reintegrate it.
7. Reuse history locally. Combine an approved glyph from one version with an approved color or layout from another when requested; do not force a whole-image rollback.
