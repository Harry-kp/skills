# Lens 9 — Cognitive load & consistency

**Good looks like:** the user learns a pattern once and it holds everywhere; they never have to remember something from a previous screen; choices are few and obviously different; the product behaves predictably so attention goes to the task, not the tool.

## Checks

**Choice overload**
- No decision point with >7 undifferentiated options (menus, plans, templates, filters) without grouping, defaults, or a recommended choice.
- Options that are near-identical ("Export", "Download", "Save as") are merged or clearly contrasted.
- Settings pages: grouped, each setting with a one-line consequence, defaults marked, search when >30 settings.
- First decisions have a safe default so the user can proceed without understanding everything.

**Memory burden**
- Nothing must be remembered across screens: IDs, codes, previous values, which item was selected. Context carries forward (breadcrumb, selected-item header, prefilled fields, "copied to clipboard" instead of "note this down").
- Recently used items, last filters, last tab, scroll position restored.
- Comparison tasks show items side by side, not one at a time.
- Modes are visible (lens 4); no hidden state that changes what keys do.

**Recognition over recall**
- Actions visible as controls, not only as shortcuts or commands; pickers show choices rather than demanding typed values; icons labelled; autocomplete on free-text identifiers.
- Command palettes/CLI: fuzzy matching, recently used, suggestions on typo.

**Consistency — the component layer**
- One component per purpose: one primary button, one modal, one sheet, one toast, one table, one card, one form layout. Build the variant inventory; every extra variant without a reason is a finding.
- Same component behaves the same: all modals close on Esc, all lists sort the same way, all date pickers accept typing.
- Icons: one icon per meaning, one meaning per icon; same icon set/style.
- Positions stable: primary action, search, filters, pagination, close buttons always in the same place for their screen type.

**Consistency — the behaviour layer**
- Same gesture/key ⇒ same result everywhere (`Enter` opens, `Space` selects, `Esc` backs out one layer, `/` searches, `?` helps).
- Same word ⇒ same thing (lens 3). Same object looks the same on every screen it appears (a project card in Home, in Projects, in Search).
- Defaults consistent (sort order, date range, view mode) and remembered.
- External consistency: follows platform conventions (lens 12) so prior knowledge transfers.

**Predictability**
- Controls look like what they do (links look like links, buttons like buttons, toggles toggle instantly, not "save required").
- Actions that need a save say so; ones that apply instantly don't show a Save button.
- No surprise navigation (a "settings" click that logs you out of the current context; a link that opens a new window without indication).
- Progressive disclosure reveals in place; nothing jumps or reflows away from where the user was looking.

**Visual noise**
- Decorative elements, redundant borders, repeated labels, badges with no decision value, and always-on banners compete for attention; count them per screen.
- Notifications/badges: only for things needing action; clear when acted on.

**Chunking and sequencing**
- Long content broken into scannable sections with headers; dense screens offer a summary first and detail on demand; wizards group related questions per step.

**Learnability curve**
- A new user can do the basic task with no instruction; an experienced user has accelerators (shortcuts, bulk actions, templates, saved views) that don't clutter the basic path.

## Detection
- Component inventory screenshots → count variants per role.
- Vocabulary table → count synonyms.
- Walk a task and list every fact the user must hold in their head between screens.
- Count options at every decision point; count visible elements per screen; note everything that moved or changed shape between screens of the same type.
- Keymap diff between views (TUI/desktop).

## Fix directions
- Component rules + keymap + vocabulary + layout grammar in the remodel; retire variants; add defaults, grouping, and recommendations at overloaded choice points; carry context forward; make modes visible; move accelerators behind a finder/shortcuts layer that doesn't crowd the basic path.
