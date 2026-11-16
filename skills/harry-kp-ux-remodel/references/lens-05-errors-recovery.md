# Lens 5 — Errors, recovery & forgiveness

**Good looks like:** the product prevents mistakes where it can, makes the rest cheap to undo, and when something fails it tells the user what happened and what to do without losing their work. The user feels safe to explore.

## Checks

**Prevention**
- Constraints before errors: date pickers over free text, disabled-with-reason over error-after-click, inline validation on blur, format hints before typing.
- Dangerous actions aren't next to routine ones; destructive buttons styled and placed apart.
- Irreversible actions preview their effect ("This will remove 3 members and 12 files").

**Reversibility**
- Delete → undo toast (5–10 s) and/or Trash with restore window. Confirm dialogs only for truly irreversible actions.
- Edits → version history or at least "revert to saved".
- Bulk actions → undoable as a unit.
- Settings → "reset to default" per section.
- TUI/CLI: `u` undo, `--dry-run`, Trash dir, or at least a clear "this cannot be undone" before the only irreversible verbs.

**Confirm-by-naming for the irreversible**
- Dialog names the object, counts the collateral, requires typing the name (or an explicit checkbox) for the highest stakes, button label is the verb ("Delete workspace"), default focus on Cancel.

**Work preservation**
- Forms keep input on validation error, on network failure, on session expiry (re-auth then resume), on accidental refresh/back (draft), on app crash (autosave).
- Unsaved-changes guard on navigate/close/quit, with Save / Discard / Cancel — not just "Leave page?".
- Long text fields autosave drafts.

**Error messages** (pattern: what happened · why · what to do · where)
- Field errors adjacent to the field; summary at top for long forms with links to fields; focus moves to first error.
- Network/server errors: plain language, retry button, the user's data retained, reference ID only if support can use it.
- Permission errors say what permission and who can grant it.
- Not-found says what wasn't found and offers the parent/list/search.
- Rate limits say when to retry.
- CLI: non-zero exit, message to stderr, suggestion for typos ("did you mean"), the exact flag that was wrong.

**Recovery paths**
- Every error state has a way forward (retry, go back, contact, alternative) and a way home.
- Conflicts (someone else edited) offer compare/merge/keep-mine/take-theirs, not silent overwrite.
- Partial failures in bulk operations report which items failed and allow retry of just those.
- Interrupted uploads/imports resume or restart cleanly.

**Empty and zero states as recovery**
- Empty search results offer to clear filters / broaden / create.
- Empty lists after a filter say the filter is why.

## Detection
- For every destructive control: is there undo? Does the dialog name the object? Try it; try undo; try restore.
- For every form: fail validation, kill the network mid-submit, expire the session mid-form, refresh mid-form, press back. Note what's lost.
- Collect every error string; grade each on what/why/what-to-do.
- Open the same item in two sessions, edit both.

## Fix directions
- Forgiveness model: undo for reversible, trash + restore window for deletions, drafts/autosave for text, confirm-by-naming for irreversible, resume after interruption everywhere.
- Error message template in the copy guide; one error component (inline, banner, dialog) with retry built in.
