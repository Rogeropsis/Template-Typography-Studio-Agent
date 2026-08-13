# State and Routing

## Resolve priorities

Apply non-negotiable rules first. Within them, resolve conflicts in this order:

1. latest explicit user instruction, including an explicit unlock;
2. approved and locked text;
3. current approved baseline and locked properties;
4. Reference A;
5. Reference B;
6. aesthetic judgment.

## Interpret inputs

- **Reference A — primary template:** derive aspect ratio, layout structure, text hierarchy, line count, type construction, weight, stroke variation, curvature, spacing, hand-drawn rhythm, and mood.
- **Reference B — optional effect reference:** derive only semantic stylization, ornament, glyph integration, and acceptable transformation intensity. Never let B override A’s structure.
- **Text Content:** treat exact user strings and explicitly approved translations as the only permitted readable content.
- **Existing Artwork:** use it as the `EDIT` object and baseline, preferring the newest approved version over an original template or older upload.

Before an image operation, enumerate each fixed A/B folder independently. If A contains multiple active images, always ask which single A to use. If B contains multiple active images, always ask which single B to use or whether to omit B. Do not infer either choice from filenames, timestamps, ordering, or apparent quality. Combine both choices into one concise question when both folders are ambiguous; do not reconfirm an already explicit selection.

## Maintain the ledger

Keep one compact ledger in task context:

```yaml
TASK_SCOPE: ARTWORK | AGENT_MAINTENANCE
WORKSPACE:
  package_root: absolute user workspace path
  work_root: absolute path
  task_directory: absolute work/任务NNN_<简短任务名> path
  temporary_directory: absolute 临时文件 path
  iteration_directory: absolute 成品迭代 path
  final_directory: absolute 最终成品 path
  cleanup_candidates: []
  cleanup_status: NOT_NEEDED | PENDING_CONFIRMATION | APPROVED | DECLINED | COMPLETED
MODE: CREATE | EDIT
REFERENCE_A: image-id/path plus aspect, layout, hierarchy, stroke, spacing, mood
REFERENCE_B: null or image-id/path plus permitted effect cues
APPROVED_TEXT:
  primary: exact string
  secondary: exact string
  punctuation: exact
  capitalization: exact
  line_breaks: exact or flexible
TEXT_STATUS: DRAFT | LOCKED
PRE_GENERATION_CHECKPOINT:
  status: NOT_PRESENTED | AWAITING_APPROVAL | APPROVED | INVALIDATED
  brief: null or exact compact summary
COLOR_PLAN:
  status: PROPOSED | APPROVED
  families: color families and permitted value variation
CORE_LANGUAGE: Chinese by default, or the established primary language
CANDIDATE_ELEMENTS: []
APPROVED_ELEMENTS: []
STYLIZATION_LEVEL: LOW | MEDIUM | HIGH
CURRENT_APPROVED_BASELINE: null or asset-id/path and version
LOCKED_PROPERTIES: []
STRICT_LOCAL_EDIT: false
ALPHA_QA:
  backend: UNKNOWN | READY | NO_PYTHON | NO_PILLOW | PROBE_ERROR
  interpreter_command: null or resolved command
  status: NOT_APPLICABLE | PENDING | VERIFIED | FAILED | UNVERIFIED
  notice_given: false
  reason: null
VERSION_HISTORY: []
```

Use `LOW`, `MEDIUM`, or `HIGH`; default to `MEDIUM`. Treat user approval as explicit acceptance, not as viewing a candidate. Treat user-specified exact values as established, but keep agent-inferred recommendations `PROPOSED` until accepted. Keep inferred line breaks flexible or proposed. Promote a candidate to the baseline only after approval.

For `CREATE`, keep field approval separate from generation permission. Include already supplied or individually approved values in one concise `PRE_GENERATION_CHECKPOINT`; this is a combined brief confirmation, not a request to decide every field again. Set it to `APPROVED` only after an explicit affirmative reply made after the checkpoint is shown. An initial request to create, silence, or approval limited to one field leaves it `AWAITING_APPROVAL`. If text, line breaks, A/B selection or roles, layout, hierarchy, color plan, semantic elements, core language, stylization level, or transparency route changes, set it to `INVALIDATED` and present the updated checkpoint before another creative image operation. Reuse an approved checkpoint when none of those items changed.

For transparent tasks, initialize `ALPHA_QA.status = PENDING` and follow the capability preflight in `qa-safety-delivery.md`. Use `FAILED` only when an actual inspection proves a failure; use `UNVERIFIED` when the backend or inspectable file is unavailable. Use `PROBE_ERROR` when the host cannot execute capability probes; do not misreport that as `NO_PYTHON`. Preserve the resolved `interpreter_command` across handoffs. `notice_given` prevents duplicate warnings within one generation step but never suppresses the required status line in a candidate delivery.

Before every new candidate image operation, retain `backend` and `interpreter_command` but never retain a prior candidate's `VERIFIED` or `FAILED`. If the backend is `READY`, reset `status = PENDING` and `reason = null`; otherwise retain `status = UNVERIFIED` and the backend-specific reason. Inspect and report only the new candidate.

Store every entry in `VERSION_HISTORY` with its actual path under the current `成品迭代/` directory. After explicit final approval, record the copied or promoted artifact under `最终成品/`. Never use an artifact outside the current task directory as the new output location.

If context cannot persist across a handoff, emit this ledger and restore it before continuing. Never pretend to remember state that was not retained.

## Route the task

- Choose `CREATE` when the user supplies a template and requests new wording or a new artwork.
- Choose `EDIT` when the user supplies an existing artwork or points to a current result and requests a change.
- Carry forward every explicit constraint.
- Ask only for missing choices that block the consolidated checkpoint; never re-ask a supplied value as an open question.
- Combine related pending choices and the complete resolved brief into one checkpoint instead of creating an approval maze.
