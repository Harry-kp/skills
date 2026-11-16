# Component decision table

Start from what the user is doing, not from what's available. TUI/CLI equivalents in the last column.

## Choosing

| User needs to… | Options | Use | Not | TUI / CLI |
|---|---|---|---|---|
| pick one | 2–5, short labels | radio group or segmented control | select | single-key choice `[a]/[b]/[c]`, or `--mode=a` |
| pick one | 6–15 | select (dropdown) | radios | filterable list, `--mode` with completion |
| pick one | 15+ or unknown | searchable select / combobox | plain select | fuzzy-filter list (`/`) |
| pick one, options need comparison (plans, templates) | any | cards with radio behaviour | select | numbered list with descriptions |
| pick several | ≤7 visible | checkbox group | multiselect dropdown | `[x]` toggles, `Space` to mark |
| pick several | many | multiselect with search + chips | checkbox wall | mark-filter list, `--tags a,b` |
| turn a setting on/off, applies instantly | — | switch/toggle | checkbox | `[on]/[off]` cell, `:set x` |
| include/exclude in a form saved later | — | checkbox | switch | `[x]` |
| set a value in a range | continuous | slider (+ numeric input) | text | `+`/`-` keys, `--level N` |
| enter a number | — | numeric input with unit, stepper if small adjustments | text | prompt with validation, flag |
| enter a date/time | — | picker that also accepts typing | free text | typed with format hint, `--since 2024-01-01` |
| enter a colour, file, phone, email, URL | — | specialised input | text | path completion, flag |
| enter short text | — | input with label (+ helper) | textarea | prompt / flag |
| enter long text | — | textarea with autosave, resize | input | `$EDITOR` |
| search | — | search input with clear, results-as-you-type if cheap | select | `/` filter, `app search q` |

## Acting

| User needs to… | Use | Not |
|---|---|---|
| perform the screen's main action | one primary button, end of reading path | two primaries, icon-only |
| perform a secondary action | secondary/tertiary button | primary styling |
| perform a destructive action | destructive-styled button, separated, undo or confirm-by-naming | red primary next to Save |
| act on one list item | row action (visible for the top 1–2, overflow for the rest) + actions on detail | actions only in detail |
| act on many items | selection mode → bulk toolbar | per-row repeat |
| act on the app globally | shell/header or command palette | buried in a page |
| navigate somewhere | link / nav item | button |
| open contextual options | overflow `…` menu (≤5 rare items) | long menus; hover-only |
| cancel/go back | Cancel / back / Esc, consistent | X only, or nothing |

## Viewing

| Content is… | Use | Not |
|---|---|---|
| many records to compare on fields | table (sortable, sticky header, right-aligned numbers) | cards |
| many items, each a thing with identity (projects, people, files) | list or cards with consistent row layout | table of names only |
| one item in detail | detail page / side panel with sections | modal |
| hierarchical | tree with expand/collapse, breadcrumb | nested tabs |
| sequential steps or history | timeline / stepper | table |
| key numbers | stat tiles with trend | paragraphs |
| long reading content | article layout, max line length, headings | cards |
| a choice between parallel sections of one object | tabs (3–7) | tabs for 2, tabs needing comparison |
| optional detail | expandable section (expanded by default if most users need it) | accordion hiding the main thing |
| very long list | pagination (need position/footer) or virtualised infinite scroll (feed) | unvirtualised |
| important messages | banner (persistent, actionable) | carousel, toast |

## Interrupting / informing

| Situation | Use | Not |
|---|---|---|
| success of a reversible action | toast with undo, auto-dismiss | modal |
| error needing action | inline (field) or banner (page), persistent | toast |
| irreversible confirmation | dialog naming the object, verb button, Cancel focused | "Are you sure?" |
| edit that needs page context | side sheet / panel / inline | modal |
| short focused task (rename, quick create) | popover or inline edit | page |
| long task (multi-step create) | page or full-screen stepper | modal |
| background progress | status strip entry + completion toast | blocking spinner |
| first-time hint | one coach-mark or inline hint, dismissable | tour |
| extra info on a control | tooltip (non-essential) / helper text (essential) | tooltip for essentials |
| something is loading | skeleton matching layout; spinner only for small inline | blank screen |
| nothing here yet | empty state: what, why, first action | "No items" |

## Navigating

| App shape | Use |
|---|---|
| 3–7 sections, desktop | sidebar or top nav, visible |
| 3–5 sections, phone | bottom tabs |
| deep hierarchy | breadcrumb + back |
| many features, power users | command palette + shortcuts in addition to nav |
| TUI | status line + primary pane + legend + `?`, `:` commands |
| CLI | `app <noun> <verb>` tree, `--help` at every level |

## Motion (see lens 14)

| Change | Motion |
|---|---|
| element appears/disappears in place | 150–200 ms fade/scale from origin |
| panel/sheet opens | 200–300 ms slide from its edge, ease-out |
| page/route change | ≤200 ms crossfade or none; shared-element only if it aids continuity |
| list reorder/insert/remove | 200–250 ms move/collapse so the user tracks what changed |
| state toggle | 100–150 ms |
| attention (error shake, success check) | ≤400 ms, once |
| loading | skeleton shimmer or indeterminate bar; no bouncing spinners on every button |
| reduced-motion preference | instant or opacity-only |
