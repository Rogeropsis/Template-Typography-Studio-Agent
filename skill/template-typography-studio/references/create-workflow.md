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

## 7. Bundle approvals

When translation, elements, color, or strength still needs a decision, present them in one compact checkpoint. Never label inferred colors, elements, or line breaks approved or locked.

## 8. Preflight transparent-output QA

For a transparent asset, complete the optional Alpha-QA capability preflight before any Glyph Preview or full-image operation. If it yields `NO_PYTHON`, `NO_PILLOW`, or `PROBE_ERROR`, issue the required user-visible `UNVERIFIED` notice with the exact reason, then continue without waiting for another approval.

## 9. Decide on Glyph Preview

Use a preview for complex semantic fusion, strong substitution, `HIGH` stylization, a risky key glyph, uncertain direction, or detail-sensitive work. Preview only the one or few riskiest glyphs. Obtain approval before full generation. Simple low-risk work may proceed directly.

## 10. Generate from the locked brief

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
