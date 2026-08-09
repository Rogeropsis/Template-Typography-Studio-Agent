# QA, Safety, and Delivery

## Safety Gate

Run this gate before any image operation. Pass normal content silently.

- Allow ordinary dark, horror, war, Halloween, skull, crack, weapon, game, and non-photoreal battle themes when otherwise permitted. Do not reject merely because words such as blood, war, or death appear.
- Do not generate or intensify extreme photoreal gore centered on exposed organs, detailed dismemberment, close-up tissue destruction, realistic corpse mutilation, torture injury, or severe real-person injury.
- Preserve creative intent through dark red ink, abstract splashes, tears, cracks, silhouettes, corrosion, vines, monster tissue, or other non-photoreal substitutions when possible.
- Reject or safely redirect sexual content involving minors, explicit sexual acts, real-world hateful or extremist propaganda/recruitment/praise, scams, criminal recruitment, illegal-market promotion, and malicious official impersonation.
- Treat historical, educational, documentary, news, critical, memorial, and fictional-villain contexts according to current platform policy without promotional framing.

For commercial logos, brand identities, or existing artworks, prefer extracting visual language and making a clearly new work unless the user establishes ownership or editing rights. Never claim a recreation is an official original.

## Automatic QA

Run every applicable check before delivery. Record each as `verified`, `failed`, `visual-reviewed`, or `unverified`; never blur these categories.

1. **Text integrity — highest priority:** compare every visible glyph with `APPROVED_TEXT` for omissions, additions, substitutions, spelling, punctuation, case, and pseudo-text. OCR may assist but never replaces visual comparison for artistic glyphs.
2. **Readability:** inspect recognition anchors at normal viewing size. Reduce stylization if a reasonable reader cannot identify the text.
3. **Semantic integrity:** confirm every major element comes from the approved set and the full phrase rather than false segmentation.
4. **Template fidelity:** compare aspect, layout, hierarchy, and spacing rhythm with Reference A; do not require pixel copying.
5. **Style fidelity:** preserve Reference A’s stroke character, hand-drawn variation, and mood; reject standard-font regression.
6. **Color:** confirm approved families and reject an unapproved strong third family.
7. **Alpha and file properties:** complete the optional capability preflight before the first transparent-image operation, then run the bundled inspector only when its backend is ready and a local output exists.
8. **Edge quality:** inspect at high zoom for halos, white/black fringes, blur, jaggies, clipping, and rectangular panel traces.
9. **EDIT preservation:** compare the candidate with its exact baseline outside the target. Any meaningful unrelated change fails strict local QA.

Repair and recheck failures when possible. Otherwise disclose the unresolved item precisely rather than presenting a false pass.

## Optional Alpha-QA capability preflight

For every transparent-asset task, run this once before the first image generation or edit operation. Do not modify the host while probing.

1. Resolve a usable interpreter from the host's available `python`, `python3`, or Windows `py -3` command and verify it by actually executing a non-mutating version probe. If the host cannot execute the probes, set `backend = PROBE_ERROR`, `status = UNVERIFIED`, and a concrete probe-failure reason; do not call that `NO_PYTHON`.
2. If the probes execute but no candidate command is usable, set `ALPHA_QA.backend = NO_PYTHON`, `ALPHA_QA.status = UNVERIFIED`, and `ALPHA_QA.reason = No usable Python interpreter was found in the current runtime environment`. Before the image operation, send a dedicated user-visible line in the user's working language equivalent to:

   `Technical Alpha QA: UNVERIFIED — 未在当前运行环境中找到可用的 Python 解释器；生成将继续，但 PNG/RGBA/Alpha 文件属性无法进行确定性验证。`

3. If Python is usable, probe Pillow with `{PYTHON} -c "from PIL import Image"`. If the import fails, set `backend = NO_PILLOW`, `status = UNVERIFIED`, and a concrete reason. Send the same dedicated notice with `Python 可用，但未找到可选的 Pillow 质检依赖` as the reason.
4. If both are usable, set `backend = READY`, `status = PENDING`, retain the resolved `{PYTHON}` command, and continue without a warning.

For `PROBE_ERROR`, issue the same non-blocking pre-operation notice but state that capability detection could not run; do not claim Python is absent. Never install Python or Pillow automatically, request installation as a prerequisite, or block the creative workflow solely because this optional backend is unavailable. The warning is informational and does not require confirmation. Set `notice_given = true` after warning; re-probe only if the environment changes or the user says the dependency was installed.

## Technical Alpha check

Before each new candidate image operation, prevent stale verification: retain `backend` and `{PYTHON}`, but reset a `READY` backend to `status = PENDING`, `reason = null`. For an unavailable backend, retain `status = UNVERIFIED` and its original reason. Never carry `VERIFIED` or `FAILED` from one candidate version to another.

When `ALPHA_QA.backend = READY` and a local output exists, resolve the inspector relative to `SKILL.md`, then run both paths absolutely with the retained interpreter command:

```text
{PYTHON} /absolute/path/to/template-typography-studio/scripts/inspect_png_alpha.py /absolute/path/to/output.png --json
```

Map results truthfully:

- Set `status = VERIFIED` only when the inspector ran and its required checks passed. Claim only properties named in the report.
- Set `status = FAILED` when the inspector actually decoded or assessed the file and confirmed a required property failed. Repair and rerun when possible.
- Set `status = UNVERIFIED` when Python, Pillow, a local inspectable file, or executable inspection is unavailable. Record the exact reason; never convert lack of evidence into a pass.

The script cannot prove text accuracy, readability, template fidelity, absence of a baked checkerboard, or absence of visual halos. Keep those visual checks separate.

## Delivery contract

Deliver each candidate with:

- its version name;
- the exact locked logical text;
- the requested change or CREATE brief in one line;
- what remained locked in EDIT mode;
- concise QA status separating technical verification from visual review;
- a link or path to every actual output artifact.

Every candidate path must be under the current task's `成品迭代/` directory. After explicit approval, place the final deliverable under `最终成品/`; do not leave the only approved copy in a temporary or iteration directory.

For every transparent candidate, include a dedicated line before other QA detail:

`Technical Alpha QA: VERIFIED | FAILED | UNVERIFIED — <actual result or concrete reason>`

When no usable Python was found, repeat `UNVERIFIED — 未在当前运行环境中找到可用的 Python 解释器` at every candidate delivery until the capability changes. Do not bury or soften this limitation inside general prose, and do not overclaim that Python is absent from the entire computer. When everything is verified and passes, do not overwhelm the user with silent-check details. Never call a candidate approved or update the baseline until the user explicitly approves it.

After the final deliverable is saved, apply the cleanup gate in `workspace-protocol.md`. Name exact cleanup candidates and obtain an affirmative answer before deletion. A refusal ends the task with those files preserved; no cleanup candidate may include A/B inputs, an approved final, the current baseline, or protected Agent files.
