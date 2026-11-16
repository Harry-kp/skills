# Lens 1 — Structure & placement (information architecture, flow, navigation, redundancy, disclosure)

Each smell: **what it looks like → how to detect it from the map/scores → the fix direction**. Cite the smell name in findings so readers can look it up.

Contents: 1 Placement · 2 Flow · 3 Navigation · 4 Redundancy · 5 Disclosure · 6 Consistency · 7 Feedback & state · 8 Forms & input · 9 Onboarding

---

## 1. Placement

**Buried frequent action** — a daily task at depth ≥2 or discoverability ≤2.
Detect: tasks table, sort by frequency × depth. Fix: promote to entry screen or a persistent bar; keep a shortcut.

**Surfaced rare action** — a once-a-year or dangerous action (delete account, reset all, factory defaults) sits next to daily controls.
Detect: entry screen controls with frequency "once". Fix: move to settings/danger zone; the freed space goes to a buried frequent action.

**Misfiled feature** — lives under a section whose name doesn't predict it (export under "Account", theme under "Security", search filters under "Help").
Detect: for each control, ask "would a stranger guess it's here from the parent label?" If no, misfiled. Fix: move to the section matching user intent; if nothing fits, the IA is missing a section.

**Hidden feature** — reachable only by shortcut, URL, right-click, long-press, secret key, or `:command` with no visible affordance.
Detect: map entries with exactly one inbound path that is a non-visible control. Fix: add a visible entry point (menu item, button, help listing). Shortcut stays as accelerator, never as the only door.

**Orphan screen** — one way in, from an unlikely place.
Detect: `screen_map.py --orphans`. Fix: either add it to the IA properly or merge it into the screen it serves.

**Settings dumping ground** — Settings contains actions ("Export data"), content ("Your invoices"), or status ("Sync: ok") rather than preferences.
Detect: list Settings children; anything that isn't a toggle/choice/value is misfiled. Fix: actions go to the object they act on; content gets its own section; status goes to a status bar/header.

**Wrong object** — an action is attached to the wrong noun (archive a *user* from the *project* screen, change *project* name from *user* profile).
Detect: for each action, ask "what does this change?" and check it lives on that thing's screen. Fix: move it; keep a cross-link if truly needed from both.

**Global thing in local place / local thing in global place** — app-wide theme toggle inside one document's menu; per-document setting in app preferences.
Fix: scope the control to the scope it affects.

---

## 2. Flow

**Wrong decision order** — asks for a detail before the user knows what they're making (pick a template before naming; choose billing plan before seeing features; pick a folder before creating the file).
Detect: in the step list, any decision that depends on information shown later. Fix: reorder to what → where/how → when → review → confirm; defer optional choices to after creation.

**Premature commitment** — irreversible or costly choice at step 1 with no preview (plan selection, region selection, destructive migration).
Fix: make it changeable later, or preview the consequence before asking.

**Dead end** — a screen with no forward action and no obvious back (success page with nothing to do; empty state with no create button; error with no retry).
Detect: screens whose only exit is browser back / Esc. Fix: every terminal screen offers the next likely action and a way home.

**Loop** — path returns the user to a screen they already completed without explaining why (save → list → same item → save…).
Detect: repeated screen ids in a task walk. Fix: land on the result, not the parent list; or show the delta.

**Detour** — intermediate screens that contribute nothing to the task (a landing page between nav and content; a "choose type" step with one type; a confirmation for a reversible action).
Detect: steps column minus decisions column; any screen passed with 0 decisions made. Fix: remove the screen or auto-skip when there's one option.

**Modal stack** — modal opens modal opens modal; or a modal that needs information behind it.
Detect: depth of overlay nesting ≥2. Fix: inline the first level; use a side panel or full screen for anything that needs context.

**Confirmation spam** — "Are you sure?" on reversible actions; forced acknowledgement of non-events.
Detect: confirmation-load column > 0 on tasks that have undo. Fix: undo instead of confirm; confirm only irreversible/destructive and name the thing being destroyed.

**Split journey** — one task requires visiting two unrelated areas (create item in A, then enable it in B's settings, then assign it in C).
Detect: task walk touches ≥3 top-level sections. Fix: single flow with inline sub-steps; or a wizard for first-time, direct access after.

**Context loss** — after an action the user lands somewhere that forgets what they were doing (back to page 1 of the list, filters reset, scroll position lost, form cleared on validation error).
Fix: return to the exact prior state; preserve filters, page, scroll, draft.

**Interrupt without resume** — login expiry, permission prompt, or update mid-task that drops the task.
Fix: resume to the same step with data intact.

---

## 3. Navigation

**Too many top-level items** — >7 primary nav entries (web/mobile) or a TUI whose first screen is a 20-item menu.
Fix: group by intent; demote rare ones to a "More" with ≤5 or to search/command palette.

**Too few / everything under one** — a single "Menu" hiding the whole product.
Fix: surface 3–5 primary sections.

**Mixed paradigms** — sidebar on some screens, tabs on others, hamburger on a third; TUI with vim keys in one view and arrow-only in another.
Detect: control inventory per screen shows differing nav components. Fix: one shell, one key scheme.

**Inconsistent back** — Back/Esc sometimes closes a modal, sometimes leaves the section, sometimes exits the app; browser back and in-app back disagree.
Fix: define the stack once; Esc closes the innermost layer; back goes one logical level.

**Label ≠ destination** — nav item "Reports" opens a dashboard; "Dashboard" opens a list; "Home" is not the entry screen.
Fix: name sections by what you'll find there, in the user's words.

**No way home / no current-location signal** — missing breadcrumb/highlighted tab/status line; the user can't tell where they are.
Fix: persistent location indicator on every screen.

**Nav that changes shape** — menu items appear/disappear by state so users can't build a mental map.
Fix: keep positions stable; disable with a reason instead of hiding, except for permissions.

**No long-tail finder** — product with >30 features and no global search / command palette / `--help` tree.
Fix: add one; it lets you keep menus shallow.

---

## 4. Redundancy

**Duplicate path** — two different controls on the same screen do the same thing with different labels.
Detect: `screen_map.py` duplicate-target report. Fix: keep one; the other becomes a nothing.

**Near-duplicate screens** — two screens that differ by one column or filter (Active Users / All Users; Drafts / Documents with status filter).
Fix: one screen with a filter, defaulted sensibly.

**Same action, different names** — "Remove", "Delete", "Trash", "Archive" used interchangeably; "Save" vs "Apply" vs "Done".
Fix: one verb per meaning, used everywhere; document the vocabulary.

**Parallel settings** — the same preference set in two places with different defaults.
Fix: one source of truth; the second location links to it.

---

## 5. Disclosure

**Everything at once** — 40 controls on one screen, all equal weight; a form with 25 fields and no grouping.
Fix: primary action prominent; group into sections; progressive disclosure (show advanced on demand).

**Hidden everything** — the opposite: a sparse screen where every real feature is behind "…" or "Advanced".
Detect: entry screen discoverability ≤2 for most frequent tasks. Fix: pull frequent things out.

**Advanced isn't advanced** — "Advanced"/"More options" contains something most users need (the only place to set a due date).
Fix: promote it; "Advanced" is for genuinely rare toggles.

**Nested tabs** — tabs inside tabs inside a sidebar; TUI sub-sub-modes with no breadcrumb.
Fix: max two levels of sectioning; use a different device (filter, accordion, search) for the third.

**Hover/long-press-only affordances** — actions that exist only on hover or long-press with no visible hint.
Fix: visible icon or "…" with a label; keep hover as an enhancement.

---

## 6. Consistency

**Same element, different spot** — the primary button is bottom-right on one form, top-left on the next; TUI key legend moves between views.
Fix: one layout grammar.

**Same icon, different meaning** / **different icon, same meaning**.
Fix: icon vocabulary table.

**Inconsistent capitalization/tense/person** in labels ("Save changes" / "SAVE" / "Saving…" / "Let's save!").
Fix: one copy style.

**Inconsistent object ordering** — lists sorted differently on different screens without a reason.
Fix: one default sort, remembered.

**Keyboard inconsistency** (TUI/desktop) — `q` quits one view and closes another; `Enter` opens here, selects there.
Fix: single keymap; document in `?`.

---

## 7. Feedback & state

**Silent action** — click Save, nothing visibly changes.
**Status buried** — sync/connection/job status only visible on a dedicated screen; failures discovered hours later.
**State not reflected** — an item shows as active in one list and inactive in another.
**No empty-state guidance** — a blank list with no "create your first…".
**Progress with no ETA/cancel** for long operations.
Fix: feedback at the point of action; global status strip for background things; empty states that teach.

---

## 8. Forms & input

**Required fields unmarked**, **errors only at submit**, **errors far from the field**, **form clears on error**, **defaults missing** (date, currency, locale), **free text where a picker belongs** (or vice versa), **wizard for a two-field form**, **one form for twenty fields that should be a wizard**.
Fix: match form shape to field count and decision dependency; validate on blur; preserve input.

---

## 9. Onboarding

**Wizard you can't skip / can't return to**, **onboarding that explains screens instead of letting the user do the first task**, **empty product after onboarding** (no sample data, no first-step prompt), **tooltips that cover the control they explain**, **first-run asks for things the product doesn't need yet** (payment, team invites before first value).
Fix: onboarding = guide to first success, skippable, resumable, ≤3 steps before the user does something real.
