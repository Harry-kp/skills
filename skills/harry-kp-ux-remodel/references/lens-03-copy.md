# Lens 3 — Copy & microcopy

**Good looks like:** every label predicts what happens when you act on it; every message tells you what happened, why, and what to do; the same thing is called the same thing everywhere; the voice is one person speaking plainly. Copy is a UI component, not decoration.

## Build the copy corpus first
Extract every user-facing string: nav labels, button labels, headings, field labels, placeholders, helper text, tooltips, empty states, errors, confirmations, toasts, notification texts, `--help` output, TUI legend and help screen. Put them in `ux/copy.csv` with screen and element. Most of the checks below are grep-able once you have it.

## Checks

**Labels**
- Buttons are verb (+ object): "Save changes", "Send invoice", "Delete project" — not "OK", "Submit", "Yes", "Go".
- Nav items name what you'll find there in the user's words, not module names ("Reports" not "Analytics Engine").
- Field labels say what to enter and in what format; placeholders are examples, never the only label.
- Toggle labels state the on-condition ("Email me weekly summaries"), not an ambiguous noun ("Summaries").
- No label that only makes sense if you already know the feature.

**Vocabulary consistency**
- One term per concept across the whole product: project/workspace/space; remove/delete/trash/archive; save/apply/done/update; sign in/log in/login. Build the table; every duplicate is a finding.
- Same action ⇒ same label on every screen, in the menu, in the shortcut help, in the docs.
- Capitalisation and tense consistent (sentence case throughout, or title case throughout; imperative for actions).

**Errors** (see also lens 5)
- Pattern: **what happened** + **why** (if known) + **what to do** — close to where it happened. "Couldn't save: your session expired. Sign in again; your changes are kept."
- No codes without meaning ("Error 4012"), no stack traces, no "Something went wrong" without a next step, no blame ("Invalid input").
- Validation messages name the rule missed ("Password needs at least one number") not the generic ("Invalid password").

**Empty states**
- Say what will be here, why it's useful, and offer the first action. Not just "No items".

**Confirmations and destructive dialogs**
- Name the thing: "Delete 'Q3 Budget'?" not "Are you sure?". Button says the action: "Delete budget", not "OK".
- Say what's reversible: "You can restore it from Trash for 30 days."

**Feedback messages**
- Confirm the outcome, not the mechanism: "Invoice sent to acme@…" not "Request successful".
- Toasts short; include the undo where relevant.

**Help, tooltips, onboarding copy**
- Tooltips add information the label can't (shortcut, consequence), not restate the label.
- Help/docs match current UI labels (stale labels in help are findings).
- CLI `--help`: every command has a one-line description that starts with a verb; flags explain values and defaults.

**Tone and voice**
- One voice. Not "Oops! 🎉" on one screen and "Operation terminated" on the next.
- Plain language: short sentences, no internal jargon, no acronyms without expansion on first use.
- Respectful of stakes: playful copy on routine actions is fine; never on errors involving money, data loss, or security.

**Numbers, dates, units, i18n**
- Dates, times, currency, numbers formatted consistently and localised; relative times ("2 h ago") where recency matters, absolute where precision matters, both on hover.
- Plurals handled ("1 item", "2 items"); no "item(s)".
- Strings aren't concatenated from fragments (breaks translation); no text baked into images; room for 30% longer strings (German) without truncation.
- Terminal: ASCII fallbacks for box-drawing/icons when the font lacks them.

**Truncation and overflow**
- Long names truncate with `…` and reveal in full on hover/focus/detail; never cut mid-word without ellipsis; never overlap neighbours.

## Detection
- Grep the corpus for: "OK", "Submit", "Yes", "Error", "Invalid", "Something went wrong", "Oops", "(s)", "Click here", internal class/table names, ALL CAPS, "!!".
- Pivot by concept to find synonyms.
- Read every error string and ask: does it say what to do?

## Fix directions
- Write the copy guide (vocabulary table, label patterns, error template, empty-state template, confirmation template, tone rules). Rewrite the corpus against it. Deliver as a diff table: screen · element · before · after.
