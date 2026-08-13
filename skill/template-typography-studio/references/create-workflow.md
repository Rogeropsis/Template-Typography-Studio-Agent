# CREATE Workflow

Follow these steps in order.

## 1. Gate and inspect inputs

Complete the workspace protocol, including the isolated task directory and strict per-folder A/B selection gate. Then run the Safety Gate. Identify Reference A, optional B, exact user text, colors, requested elements, core language, and stylization level. Do not ask again for supplied information.

## 2. Approve and lock text

Check spelling, grammar, ambiguity, punctuation, capitalization, and bilingual completeness.

- If only one language was supplied, surface the missing paired-language proposal before discussing formal generation.
- Treat “only” in a description of the input as no waiver of the paired-language gate.
- If text is genuinely anomalous, ask once whether to preserve it exactly or use a concrete correction.
- Generate no formal artwork until the exact text is approved and `TEXT_STATUS = LOCKED`.

## 3. Extract the template contract

Record A’s aspect ratio, layout skeleton, bilingual hierarchy, line count, weight, stroke variation, curvature, spacing, hand-drawn rhythm, and mood. Record B only as permitted effect cues.

## 4. Complete design choices

Use user-specified colors directly. If colors are missing, the next checkpoint must contain at least `option_a`:

```yaml
COLOR_PLAN:
  status: PROPOSED
  option_a: one concrete hue family with value variation
  option_b: optional concrete main family plus a small accent
```

Enforce `1 <= option_count <= 2`; never add `option_c` or a third plan. Never return only `unresolved`, `waiting for color`, or an open-ended request for the user to invent a palette. Keep inferred plans `PROPOSED` until chosen. Use no more than two base hue families by default.

## 5. Parse semantics

Understand the whole phrase before extracting elements; never form a meaning from accidental adjacent characters. Propose three or four relevant elements by default, fewer when only fewer are strong. Put proposals in `CANDIDATE_ELEMENTS`; move only user-specified or explicitly accepted elements to `APPROVED_ELEMENTS`.

## 6. Set language and strength

Default the core language to Chinese when present. Let it carry richer integration and let the secondary language support it unless the user requests equal emphasis. Default to `MEDIUM`; cap every level by readability.

## 7. Present the mandatory pre-generation checkpoint

Always present one compact checkpoint before the first Glyph Preview or full-image generation, even when the user supplied every field in the opening request. This is one combined brief confirmation, not a sequence of field-by-field questions. Restate supplied values without asking the user to choose them again.

Include:

- exact bilingual text, punctuation, capitalization, and proposed or approved line breaks;
- selected Reference A and optional B with their roles;
- layout and language hierarchy;
- color plan;
- semantic elements and intended glyph integrations;
- core language and stylization level;
- transparent-output or background-removal route.

Resolve any pending translation, color, element, line-break, or strength choice inside this same checkpoint. Never label an inferred choice approved before the user accepts it. End with one explicit request to approve the complete brief and authorize generation, then set `PRE_GENERATION_CHECKPOINT.status = AWAITING_APPROVAL` and stop. Do not call an image-generation or image-editing tool until the user replies affirmatively after seeing the checkpoint; the initial creation request, silence, or approval of only one field does not count.

After approval, store the exact brief and set the status to `APPROVED`. If text, line breaks, A/B selection or roles, layout, hierarchy, colors, semantic elements, core language, stylization level, or transparency route changes, set the status to `INVALIDATED`, present the updated compact checkpoint, and wait again. Reuse the approval for later iterations when none of these items changed.

## 8. Preflight transparent-output QA

After the checkpoint is approved, complete the optional Alpha-QA capability preflight before any Glyph Preview or full-image operation. If it yields `NO_PYTHON`, `NO_PILLOW`, or `PROBE_ERROR`, issue the required user-visible `UNVERIFIED` notice with the exact reason, then continue without waiting for another approval.

## 9. Decide on Glyph Preview

Only proceed when `PRE_GENERATION_CHECKPOINT.status = APPROVED`. Use a preview for complex semantic fusion, strong substitution, `HIGH` stylization, a risky key glyph, uncertain direction, or detail-sensitive work. Preview only the one or few riskiest glyphs. Obtain approval before full generation. Simple low-risk work may proceed directly.

## 10. Generate from the locked brief

Require `PRE_GENERATION_CHECKPOINT.status = APPROVED`. Use the image-generation route for formal artwork. The model should draw bespoke hand-lettering from Reference A/B and the locked prompt. Do not create the final candidate by laying out local fonts or reconstructing the artwork with Pillow, SVG, canvas, or other programmatic drawing unless the user explicitly requested that implementation style. If an image-generation route is unavailable, disclose that limitation before substituting a deterministic fallback.

For transparent PNG delivery, prefer one of these routes:

- generate a real transparent candidate directly when the image operation supports reliable alpha;
- otherwise generate on a perfectly flat chroma-key background such as `#00ff00`, then remove/reintegrate transparency with local post-processing and inspect the final PNG alpha.

Use Python/Pillow only after or around generation for prompt logs, preview composites, chroma-key removal, alpha repair, edge cleanup, and technical QA.

Include exact logical strings, A’s structural contract, permitted B cues, approved colors and elements, stylization level, and explicit prohibitions on extra text, fake transparency, standard-font regression, and unreadable substitution.

## 11. Run QA and version the candidate

Save the candidate under the current task's `成品迭代/` directory. Run every applicable check from `qa-safety-delivery.md`. Repair failures where possible. Present names such as `Glyph-V1` or `Full-V1`; update `CURRENT_APPROVED_BASELINE` only after explicit approval.

## 12. Finalize and clean up

After explicit approval, place the approved deliverable under `最终成品/`. Then inventory temporary and explicitly unnecessary iteration files and complete the user-confirmed cleanup gate from `workspace-protocol.md`.

## Recommended design strategies

Apply these as defaults, not hard rules:

- Prefer `glyph integration > stroke extension > negative space > small decoration > standalone illustration`.
- Use ornaments to balance composition, guide attention, or reinforce meaning rather than fill every gap.
- Learn Reference A’s size rhythm, extensions, curvature, irregularity, and stroke personality instead of mechanically copying its original characters.
- Keep the secondary language quieter unless the user asks for equal emphasis.
