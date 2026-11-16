# Platform patterns — what "well-structured" looks like per surface

Read the section for your platform before drawing the remodel. The point is to remodel *into the platform's native shape*, not into a generic one.

## Web app (desktop browser)

Shell: persistent left sidebar (3–7 sections) or top tabs; header with global search / command palette (`Ctrl/Cmd-K`), current-location breadcrumb, user menu. Content area owns the task.

Depth budget: entry (0) → section list (1) → item detail (2) → item sub-tab (3, max). Anything deeper becomes a side panel or inline expansion, not a new page.

Placement rules:
- Primary action for a section lives top-right of that section's list ("+ New invoice"), repeated in the empty state.
- Actions on an item live on the item (row hover "…" *plus* a visible action on the detail page).
- Bulk actions appear when ≥1 item is selected, in a toolbar that replaces the normal one.
- Settings: left-nav within Settings grouped by Account / Workspace / Notifications / Integrations / Billing / Danger zone. Preferences only.
- Overflow "…": ≤5 items, all rare.
- Filters/sort: a bar directly above the list; persisted per list.

Flow rules: create → land on the created thing; delete → land on the parent list with an undo toast; long jobs → start, return to context, status strip shows progress.

Wireframe form: HTML mock (boxes, real labels, no styling) or annotated ASCII grid.

## Mobile (phone)

Shell: bottom tab bar, 3–5 tabs, each a stack. One floating/primary action per tab. Hamburger menus are a smell on phones unless the product is content-browsing.

Depth budget: tab (0) → list (1) → detail (2) → edit/sub (3). Beyond that, bottom sheets.

Placement rules:
- Thumb zone: primary actions bottom third; destructive actions never in the thumb zone without confirmation.
- Search: at the top of the list that it searches, not a separate tab (unless search *is* the product).
- Settings: profile tab or avatar → one scrolling list with sections.
- Gestures (swipe, long-press) are accelerators only; every gesture action also has a visible control.

Flow rules: forms ≤6 fields per screen, else stepped; keep state on back; pull-to-refresh on lists.

Wireframe form: stacked ASCII phone frames (one per screen) with arrows for transitions.

## Desktop app (Electron/Tauri/native)

Like web, plus: a real menu bar whose contents mirror the in-app actions (every command in the menu, every menu item has a shortcut listed), a command palette, resizable panels, keyboard-first. Preferences in a standard location (app menu / Ctrl-,). Window and panel layout persists.

## TUI

Shell: a status/header line (where am I, mode, counts), one primary pane (the list or editor), optional secondary pane (detail/preview), a bottom key legend showing the 5–8 most useful keys for *this* view, `?` for the full keymap, `:` or `/` for a command palette/search.

Depth budget: main view (0) → detail pane or sub-view (1) → modal prompt (2). A third level means the IA is wrong; use a filter, a search, or a command instead.

Placement rules:
- The keys for the top daily tasks are single unmodified letters, mnemonic, listed in the legend.
- Mode changes are visible (status line changes); `Esc` always backs out one layer; `q` means the same thing in every view.
- Settings live in a config file *and* an in-app `:set`/settings view that writes to it; both document every key.
- Actions on the selected item: shown in the legend when an item is selected; `Enter` opens, `Space` selects, `d` deletes with undo (`u`), never a y/N prompt for reversible things.
- Long lists: `/` filter, `j/k` + `gg/G`, page keys, and a visible "n of N" counter.
- Help lists *every* binding grouped by view; stale help is a finding.

Layout rules: must work at 80×24; at 120×40 add the secondary pane, don't change the key model. Wide chars and long strings truncate with `…`.

Wireframe form: ASCII panes at 80×24 and 120×40, legend line included, plus the keymap table.

## CLI

Shell: `app <noun> <verb> [flags]` (or `app <verb> <noun>` — pick one and stick to it). `app --help` lists nouns with one-line descriptions; `app <noun> --help` lists verbs. Daily tasks are one short command with sane defaults; rare tasks can take flags.

Placement rules:
- The most common operation is the default when `app` is run with no args, or the shortest subcommand.
- Every destructive verb has `--dry-run` and asks once unless `--yes`.
- Config: `app config get/set` + a file with documented keys; env vars for CI; precedence documented.
- Output: human by default, `--json` for scripts, stable exit codes, `NO_COLOR` respected.
- Interactive prompts only when stdin is a TTY and a required value is missing; always a flag to supply it.

Flow rules: a workflow that takes four commands daily deserves one composite command; a wizard (`app init`) is for first-run only and writes a config the user can edit.

Wireframe form: the proposed `--help` tree, before/after command sequences for the top tasks.

## Cross-platform principles

- Depth follows frequency; shortcuts exist for everything frequent.
- One navigation paradigm per surface; one keymap; one vocabulary.
- Global finder (search / palette / `--help`) carries the long tail so menus stay shallow.
- Every screen says where you are and how to leave.
- Destructive = confirm-by-naming or undo; reversible = never confirm.
- Settings are preferences; actions live on the thing they act on; status lives in a status strip.
