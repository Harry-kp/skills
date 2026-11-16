# Lens 15 — Simplification & rearrangement

**Good looks like:** every screen shows what most users need for the task at hand and nothing else; every feature has earned its place; defaults do the work; the number of things a user must look at, decide, or do is the minimum that still gets the job done. This lens is the *subtractive* pass the other lenses set up: they find problems, this one asks what to remove, merge, hide, default, or move.

Run it last, after the inventory, journeys, scores and the other lenses — you need to know what's used and by whom before cutting.

## The four moves, in order of preference

1. **Remove** — the feature/field/control/step/screen/option is unused, duplicated, obsolete, or serves the business and not the user. Needs evidence: usage data if available, otherwise journey findings + task table (no task touches it) + comparable products. Everything removed is listed in the remodel with its reason.
2. **Merge** — two things that are almost the same become one (near-duplicate screens, synonyms, parallel settings, two list views with a filter difference, two create flows).
3. **Hide (defer)** — rarely needed but legitimate: move behind "Advanced", into a finder/command palette, to a later step after creation, or to a settings page. Hidden ≠ undiscoverable: it must still be reachable with a label and findable by search.
4. **Default** — a decision most users make the same way becomes a prefilled default with the option to change; a choice that doesn't matter yet is made for them and surfaced later.

Only after these: **rearrange** — reorder and regroup what remains so the sequence matches the task and related things are together (lens 13 §E, lens 2).

## Checks per screen

- **Count** visible elements (controls, labels, badges, lines of text). Per screen type a rough ceiling: dashboard ≤12 blocks, list screen ≤8 non-row controls, form ≤7 fields visible, settings section ≤10 rows, TUI legend ≤8 keys. Above that, something should move.
- For each element: which task (by number) needs it? Which persona? How often? Elements with no task are candidates to remove; with only rare tasks, to hide.
- **Could this be a default?** Every selector, toggle, and option: what do 80% choose? Make it the default; show the choice only on demand.
- **Could this step be skipped?** Every screen in a flow: what decision is made here? If none, remove the screen. If one option, auto-select.
- **Could these be one?** Adjacent buttons/menus/screens with overlapping purposes.
- **Is this explaining something that shouldn't need explaining?** Helper text, tooltips, tours, long labels, and banners are often patches over a structure problem. Fix the structure; delete the patch.
- **Is this here for the business, not the user?** Upsell blocks, promotions, feature announcements inside the working area. Move them out of the task path (lens 10 if manipulative).
- **Does the first-timer screen equal the expert screen?** Progressive disclosure: basic by default, "show more" for depth, remembered per user.
- **Feature creep sections**: "Tools", "Utilities", "Misc", "More", "Other", "Labs" — read every item; most are hide/merge/remove candidates.

## Checks per flow

- Steps vs. decisions: steps that make no decision go. Decisions that can be deferred go later. Decisions that 80% make the same way become defaults.
- Confirmations on reversible actions go (lens 5).
- Required data at creation that the product doesn't use until later moves to later.
- Two entry points to the same flow with different first screens merge.

## Checks per app

- Navigation items: every top-level item must map to a frequent task or a primary object. Others become children or finder entries.
- Settings: each setting must change something a real persona wants to change; "settings nobody touches" are removal/default candidates. Count settings; >40 means a search box and grouping at minimum.
- Features: list every feature with its tasks and personas; those with none are flagged for removal or sunset with a migration note.
- Duplicate ways to do the same thing (keyboard, menu, button, gesture) are *fine* as accelerators — but the *visible* way should be one.

## Rearrangement rules (what survives)

- Order by task sequence, then by frequency, then alphabetically — never by the order features shipped.
- Group by user intent (what am I trying to do), not by data type or team.
- Actions next to their object; filters next to their list; status next to what it describes.
- The screen's primary action in the template's primary position (lens 2/13); destructive apart.
- Symmetric layouts for symmetric things (every list screen built the same); asymmetric only to signal hierarchy.
- Keep stable positions across screens so nothing has to be re-found.

## Detection
- Element count per screen from the inventory; task-mapping table (element → task IDs → persona → frequency); usage analytics if the user can provide them; journey friction points tagged "hesitation" at a choice (over-choice) or "surprise" at a step (unneeded step).
- The "stranger test": show the screenshot to the first-timer persona (narrate); every element they can't explain is a candidate.

## Fix directions
- Produce the **subtraction ledger** in the remodel: a table of every remove / merge / hide / default decision with evidence and migration note, then the rearranged layout per screen (wireframe). Target numbers: fewer elements per screen, fewer steps per top task, fewer settings, fewer nav items — report the before/after counts.
