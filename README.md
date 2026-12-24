# SKILLZ
skill.md for conforming to ARIA in HTML

---
name: "aria-in-html"
description: "Check or write role and aria-* attributes on HTML elements against W3C ARIA in HTML. Use for HTML or component code review, accessibility audits and ARIA remediation."
---

# ARIA in HTML conformance

Based on W3C ARIA in HTML (https://www.w3.org/TR/html-aria/). The rules are condensed and reworded from the spec source (w3c/html-aria, gh-pages branch, read 24 December 2026). The published Recommendation is normative: check it when a finding is disputed.

## How to apply

1. For each element with `role` or `aria-*`, work out its context first: `href`, `alt`, `type`, `list`, accessible name, ancestors, parent.
2. Check the role (element tables), then naming, then attribute/native conflicts, then descendants.
3. Report each finding with: the code, the rule, the level, a fix.
4. Levels:
   - **Error**: breaks MUST / MUST NOT, or uses a role or attribute the element does not allow.
   - **Warning**: SHOULD / SHOULD NOT, NOT RECOMMENDED, or a deprecated feature.
5. These are authoring conformance rules, not a WCAG test. Do not report a finding as a WCAG failure without showing the user impact. Conforming markup can still be inaccessible.

## Core rules

- MUST NOT use `role` or `aria-*` in ways that conflict with the tables below.
- NOT RECOMMENDED: setting a role or attribute that repeats the implicit semantics. Checkers SHOULD flag a redundant role. Justified exception: `role=list` where removing list markers makes a browser drop list semantics.
- Only roles and attributes the element allows may be used.
- Do not use abstract roles. Avoid `generic`: use `div` or `span`, or `none`/`presentation` to remove a role.
- SHOULD use lowercase for role values and token-type `aria-*` values.
- Do not override interactive elements with non-interactive roles (for example `<button role=heading>`).
- ARIA never changes HTML parsing or content models (a `div role=link` still cannot sit inside `p`).

## Element rules

Unless stated otherwise, an element may take global `aria-*` plus the `aria-*` of its allowed roles. Its implicit role is allowed but NOT RECOMMENDED. † = naming prohibited.

### Any role

- Any role, `generic` SHOULD NOT be used: `a` without `href`†, `b`†, `bdi`†, `bdo`†, `data`†, `div`†, `i`†, `pre`†, `q`†, `samp`†, `small`†, `span`†, `u`†
  - Exception: a `div` that is a direct child of `dl` allows only `none` or `presentation`.
- Any role: `abbr`†, `canvas`, `cite`†, `kbd`†, `mark`†, `rp`†, `rt`†, `ruby`, `var`†
- Any role, implicit role NOT RECOMMENDED: `address` (group), `blockquote`, `code`†, `del`† (deletion), `dfn` (term), `em`† (emphasis), `hgroup` (group), `ins`† (insertion), `output` (status), `p`† (paragraph), `s`† (deletion), `strong`†, `sub`† (subscript), `sup`† (superscript), `svg` (graphics-document), `table`, `tbody`/`thead`/`tfoot` (rowgroup), `time`†

### No role and no aria-*

`base`, `col`, `colgroup`, `head`, `input type=hidden`, `link`, `map`, `meta`, `noscript`, `param`, `script`, `slot`, `source`, `style`, `template`, `title`, `track`

### Only the implicit role (NOT RECOMMENDED to set it)

| Element | Implicit role | Notes |
|---|---|---|
| `area[href]` | link | |
| `caption`† | caption | global attributes only |
| `datalist` | listbox | no `aria-*` |
| `details` | group | |
| `html` | generic | `document` or `generic` only, both NOT RECOMMENDED; no `aria-*` |
| `body`† | generic | `generic` SHOULD NOT be set; MUST NOT use `aria-hidden=true` |
| `main` | main | |
| `math` | math | |
| `meter` | meter | SHOULD NOT use `aria-valuemin`/`valuemax` |
| `optgroup` | group | |
| `option` (in a select or datalist) | option | SHOULD NOT use `aria-selected` |
| `progress` | progressbar | SHOULD NOT use `aria-valuemax` |
| `textarea` | textbox | |

### Restricted roles

| Element | Allowed roles (other than implicit) |
|---|---|
| `a[href]` | button, checkbox, menuitem, menuitemcheckbox, menuitemradio, option, radio, switch, tab, treeitem; doc-backlink, doc-biblioref, doc-glossref, doc-noteref. `aria-disabled=true` NOT RECOMMENDED (remove `href` instead) |
| `area` without `href`† | button, link. `generic` SHOULD NOT |
| `article` | application, document, feed, main, none, presentation, region |
| `aside` | feed, none, note, presentation, region, search; doc-dedication, doc-example, doc-footnote, doc-glossary, doc-pullquote, doc-tip |
| `audio`, `video` | application |
| `br`, `wbr` | none, presentation. Only `aria-hidden` |
| `button` | checkbox, combobox, gridcell, link, menuitem, menuitemcheckbox, menuitemradio, option, radio, separator, slider, switch, tab, treeitem. As first child of `select`: no role, no `aria-*` |
| `dd` | no role (global + `definition` attributes) |
| `dialog` | alertdialog |
| `dl` | group, list, none, presentation |
| `dt` | listitem |
| `embed`, `iframe` | application, document, img, image, none, presentation |
| `object` | application, document, img, image |
| `fieldset` | none, presentation, radiogroup |
| `figcaption`† | group, none, presentation |
| `figure` with `figcaption` | doc-example only |
| `figure` without `figcaption` | any |
| `footer`, `header` | group, none, presentation. `footer` also doc-footnote. † when generic |
| `form` | none, presentation, search. Landmark only when named |
| `h1`–`h6` | none, presentation, tab; doc-subtitle |
| `hr` | none, presentation; doc-pagebreak |
| `label` associated with a control | no role; † |
| `label` not associated | any (`generic` SHOULD NOT); global attributes; † if generic or a naming-prohibited role |
| `legend`† | no role; global attributes only |
| `li` in a list | listitem only |
| `li` outside a list | any |
| `menu`, `ol`, `ul` | group, listbox, menu, menubar, none, presentation, radiogroup, tablist, toolbar, tree |
| `nav` | menu, menubar, none, presentation, tablist; doc-index, doc-pagelist, doc-toc |
| `picture` | no role; only `aria-hidden` |
| `search` | form, group, none, presentation, region |
| `section` | alert, alertdialog, application, banner, complementary, contentinfo, dialog, document, feed, group, log, main, marquee, navigation, none, note, presentation, search, status, tabpanel; `generic` SHOULD NOT; DPub: doc-abstract, -acknowledgments, -afterword, -appendix, -bibliography, -chapter, -colophon, -conclusion, -credit, -credits, -dedication, -endnotes, -epigraph, -epilogue, -errata, -example, -foreword, -glossary, -index, -introduction, -notice, -pagelist, -part, -preface, -prologue, -pullquote, -qna, -toc |
| `select` (drop-down) | menu. SHOULD NOT use `aria-multiselectable` |
| `select` (list box) | none other than listbox. SHOULD NOT use `aria-multiselectable` |
| `selectedcontent`† | inside `select`: no role or `aria-*`. Elsewhere: any (`generic` NOT RECOMMENDED) |
| `summary` for its parent `details` | no role; global attributes, `aria-disabled`, `aria-haspopup` only |
| `summary` otherwise | any |
| `tr` | in table/grid/treegrid: row only. Otherwise any |
| `td` | in table: cell only; in grid/treegrid: gridcell only; otherwise any |
| `th` | in table: columnheader, rowheader, cell; in grid/treegrid: columnheader, rowheader, gridcell; otherwise any |

`header` and `footer` are banner and contentinfo unless inside `article`, `aside`, `main`, `nav`, `section` or an element with the matching role, where they are generic.

### img

| Case | Allowed |
|---|---|
| Non-empty `alt` or other accessible name | button, checkbox, link, math, menuitem, menuitemcheckbox, menuitemradio, meter, option, progressbar, radio, scrollbar, separator, slider, switch, tab, treeitem; doc-cover |
| No `alt` and no name | only none or presentation (img/image NOT RECOMMENDED) |
| `alt=""` and no name | only none or presentation (NOT RECOMMENDED); no `aria-*` except `aria-hidden=true` |

### input

| Type | Allowed |
|---|---|
| button | as `button` roles |
| image, reset, submit | button-type roles are allowed but NOT RECOMMENDED; SHOULD consider `button`. (`combobox` is listed for reset and submit, not image) |
| checkbox | menuitemcheckbox, option, switch; button with `aria-pressed`. MUST NOT use `aria-checked` |
| radio | menuitemradio. MUST NOT use `aria-checked` |
| color | no role; global + `aria-disabled` |
| file | no role; global + `aria-disabled`, `aria-invalid`, `aria-required` |
| date, datetime-local, month, password, time, week | no role; global + `textbox` attributes |
| text, missing or invalid type (no `list`) | combobox, searchbox, spinbutton |
| email, tel, url (no `list`) | textbox only |
| search (no `list`) | searchbox only |
| text, search, tel, url, email with `list` | combobox only. SHOULD NOT use `aria-haspopup` |
| number | spinbutton only |
| range | slider only. SHOULD NOT use `aria-valuemin`/`valuemax` |

### Custom elements

- Role set through `ElementInternals`: no `role` attribute.
- Autonomous, no internals role: any role (`generic` SHOULD NOT); † if generic or a naming-prohibited role.
- Form-associated, no internals role: button, checkbox, combobox, group, listbox, progressbar, radio, radiogroup, searchbox, slider, spinbutton, switch, textbox; `generic` SHOULD NOT; † if generic.

## Naming

- MUST NOT use `aria-label` or `aria-labelledby` on an element marked † while it keeps its implicit role.
- Naming is allowed once an explicit role that permits author naming is set (for example `<span role=button tabindex=0 aria-label="...">`).

## ARIA and native HTML attributes

Where both are present the browser uses the native one. SHOULD NOT specify both.

| Native | ARIA | Rules |
|---|---|---|
| `checked` / `indeterminate` | `aria-checked` | MUST NOT use where it can contradict the native state. Allowed on other elements whose role supports it |
| `disabled` | `aria-disabled` | ARIA alone is allowed. With `disabled`: `true` SHOULD NOT, `false` MUST NOT |
| `required` | `aria-required` | ARIA alone is allowed. With `required`: `true` SHOULD NOT, `false` MUST NOT |
| `readonly` | `aria-readonly` | With `readonly`: `true` SHOULD NOT, `false` MUST NOT |
| `contenteditable` (editable) | `aria-readonly` | MUST NOT set `true` |
| `placeholder` | `aria-placeholder` | ARIA alone is allowed. MUST NOT use both |
| `max`, `min` | `aria-valuemax`, `aria-valuemin` | SHOULD NOT use ARIA where the native attribute is allowed. MUST NOT use both |
| `colspan`, `rowspan` | `aria-colspan`, `aria-rowspan` | SHOULD NOT use both. MUST NOT use both with different values |
| `hidden` | `aria-hidden=true` | Together: NOT RECOMMENDED. MUST NOT with `hidden=until-found` |

Do not use `aria-hidden` on focusable elements (including `tabindex=-1`) or on `body`. For `body`, `aria-hidden=true` is an explicit MUST NOT. For focusable elements, the spec leaves them out of what authors MAY do but states no explicit MUST NOT: report as an Error and say so.

When using `aria-disabled` in place of `disabled`, script the control so it really is inoperable.

## Deprecated (warn)

- Roles: `directory`, `doc-biblioentry`, `doc-endnote`
- Attributes: `aria-dropeffect`, `aria-grabbed`

DPub roles are conforming but intended for digital publishing. Test manually if used on a website.

## Allowed descendants of explicit roles

"No interactive" = no interactive content, including elements given interactive roles.

| Roles | Descendants |
|---|---|
| button, checkbox, menuitem, menuitemcheckbox, menuitemradio, option, radio, switch, tab | phrasing; no interactive; no `tabindex` |
| link | flow; no interactive; no `tabindex` |
| img, image | phrasing; no interactive |
| code, definition, deletion, emphasis, heading, insertion, paragraph, scrollbar, separator, slider, strong, subscript, superscript, term, time, tooltip, treeitem | phrasing |
| meter / progressbar | phrasing; no `meter` / no `progress` |
| alertdialog, application, dialog, document, generic, group, math, radiogroup, tabpanel | flow |
| alert, article, blockquote, cell, combobox, complementary, directory, feed, figure, gridcell, listitem, log, main, marquee, navigation, note, region, rowheader, search, searchbox, spinbutton, status, textbox, timer, toolbar | flow; no `main` |
| banner, columnheader, contentinfo | flow; no `main`, `header`, `footer` |
| caption | flow; no `main`, `table` |
| form | flow; no `form` |
| grid, list, listbox, menu, menubar, row, rowgroup, table, tablist, tree, treegrid | WAI-ARIA Required Owned Elements |
| none, presentation | transparent |
