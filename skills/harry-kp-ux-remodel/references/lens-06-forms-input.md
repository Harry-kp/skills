# Lens 6 — Forms & input

**Good looks like:** the form asks only what it needs, in the order a person would think of it, with the right control for each answer, sensible defaults, validation that helps before it scolds, and a clear end.

## Checks

**Scope and order**
- Every field earns its place: used by the product immediately, or clearly optional. "Optional" fields in a required-looking form are findings; asking for phone/company/avatar at signup before first value is a finding.
- Order follows the user's mental model: identity → core content → details → settings; never a dependent choice before the thing it depends on.
- Field count: ≤7 on one screen; more becomes grouped sections or a stepped flow with progress and back. A wizard for two fields is also a finding.

**Right control for the answer**
- Few known options → radios/segmented; many known → select with search; yes/no → toggle (state-labelled) or checkbox (for lists of options); dates → picker with typed entry allowed; numbers → numeric input with unit; free text only when answers are free.
- Multi-select shows what's selected; long selects are searchable.
- TUI: single-key choices for ≤5 options, filterable list for more; `Tab`/`Shift-Tab` between fields; `Enter` submits only from the last field or explicit action.
- CLI: flags for everything a prompt asks; prompts only on TTY when a required value is missing.

**Labels, hints, requirements**
- Visible label for every field (placeholders aren't labels). Required marked (or optional marked — pick one convention). Format shown before error ("DD/MM/YYYY", "At least 8 characters").
- Helper text answers "why do you need this?" for sensitive fields.

**Defaults and prefill**
- Sensible defaults (today, current user, last used, locale currency); remembered previous choices; prefill from context (creating from within a project selects the project).
- Browser autofill works: correct `autocomplete` and input types (email, tel, url).

**Validation timing and tone**
- Validate on blur for format; on submit for cross-field; never on every keystroke before the user finished (except live strength meters). Errors clear when fixed.
- Error adjacent, specific, non-blaming; focus moves to first error; summary for long forms.
- Server-side errors map back to the field.

**Keyboard flow**
- Tab order = visual order; `Enter` submits from text fields (not from textareas); `Esc` cancels; focus visible; no focus traps in pickers.

**Submission**
- One clear primary submit, labelled with the verb; disabled until valid *only* if the reason is shown; shows progress; prevents double submit; lands on the result.
- Cancel/Discard asks only if the user typed something.

**Editing existing data**
- Edit form prefilled; shows what changed; save vs. cancel clear; inline edit for single fields where that's faster; bulk edit for repetitive changes.

**Input affordances**
- Password: show/hide, paste allowed, requirements upfront, strength feedback.
- File upload: drag-drop + browse, accepted types and size stated, progress, remove, preview.
- Search inputs: clear button, Enter and live modes consistent, recent searches.
- Numeric: steppers where small adjustments are common; units displayed.

**Accessibility in forms** (see lens 8)
- Label programmatically associated; error announced; group labels (fieldset/legend) for radio groups; required indicated not only by colour.

## Detection
- For every form: count fields, mark required/optional, check order against dependency, check control type per field, run the validation/timing tests, test keyboard-only completion, test autofill.
- Try the form with everything empty, everything default, and realistic data.

## Fix directions
- Form rules in the component guide: label position, required convention, validation timing, error placement, submit placement, when to step. Reorder and trim each form against the task it serves; move "later" fields to post-creation settings.
