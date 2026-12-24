# aria-in-html skill tests

100 snippets with expected verdicts, written from the ARIA in HTML spec source
(w3c/html-aria, gh-pages, 24 December 2026), not from the skill.

## Conformance tests

1. `python3 run.py prompt > prompt.txt`
2. In a new chat or agent with the skill available, send `prompt.txt`. Do not attach `cases.json`.
3. Save the JSON reply as `results.json`.
4. `python3 run.py score results.json`

Run it two or three times: model answers vary. Run it once without the skill too,
to see what the skill adds.

## Trigger tests (manual)

Should use the skill:
- "Is `<a href="#" role="button">` OK?"
- "Review this React component's ARIA." (paste a component)
- "Why does our checker reject aria-label on a div?"

Should not use the skill:
- "What colour contrast does AA body text need?"
- "Write alt text for this photo."
- "How do I centre a div?"

## Behaviour checks (manual)

On a review of real code, the reply should:
- give the code, rule, level and fix for each finding
- not call a conformance finding a WCAG failure without showing user impact
- ask for, or state its assumption about, missing context (parent, accessible name)
- not add ARIA where native HTML already does the job

## Cross-check with the Nu HTML Checker (vnu 26.12.22)

The checker is a second opinion, not the answer key. Where it differs, the expected
verdict follows the spec text:

- Stricter than the spec's SHOULD / NOT RECOMMENDED (reports errors): `role=generic`,
  `role=presentation` with `alt=""`, redundant `aria-colspan`, uppercase values.
- Does not report: extra ARIA on an `alt=""` image, `searchbox` on an input with `list`,
  `aria-hidden` on a button, block content in `role=heading`, `role=banner` on a
  header inside `article`.
- Reports only a warning: interactive content inside `role=button` or `role=link`.

## Not covered

Every element, role and DPub role; custom elements with `ElementInternals`;
most of the allowed-descendants table. Passing does not prove the skill is complete.
