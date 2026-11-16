---
name: harry-kp-ux-remodel
description: "Full UX/UI audit and remodel of a whole product (TUI, CLI, web, desktop, mobile). Drives every screen and checks it through fifteen lenses: structure & feature placement (buried, hidden, over-nested), flow & navigation, visual hierarchy, copy, feedback, errors & recovery, forms, onboarding, accessibility, cognitive load, trust & dark patterns, performance feel, platform fit, correct & non-duplicated components and design-system adherence, motion & animation, and simplification/rearrangement. Delivers a scored audit with evidence and persona journeys, then a complete remodel (IA, nav, flows, component kit, motion spec, copy guide, wireframes, migration plan); implements on request. Use whenever the user wants to review, audit, simplify, remodel, redesign, restructure or polish UX/UI; says the app is clunky, confusing, cluttered or inconsistent; wants the right components, deduplicated components, better animations, onboarding or discoverability; or asks if it makes sense to users. Not for bug-hunting."
---

# UX Remodel

The question this skill answers: **"Can a person who wants to do X find X, do it in the obvious place and order, understand what's happening, recover when it goes wrong, and feel in control — without being told?"** Bugs belong to QA. Branding belongs to design. Everything in between — structure, flow, clarity, feedback, forgiveness, consistency, inclusivity, trust — belongs here.

Most UX rot is accretion, not bad design: features bolted where there was room, copy written by whoever shipped the feature, three generations of button styles, an onboarding nobody revisited. Your job is to see the product whole, the way nobody on the team has had time to, and then describe the product they'd build if they started today knowing everything they know now.

## The method

```
1. Inventory    → every screen, control, state and path (the screen map + screenshot per screen)
2. Users & tasks → who uses this, what they come to do, how often; 2–3 personas; top 15–20 tasks
3. Journeys     → walk each persona through their top tasks on the real product; note every moment of friction
4. Lenses       → audit every screen through the 15 lenses (references/lens-*.md); log findings as you go
5. Score        → task-cost table + per-lens scorecard (1–5); compute what hurts most
6. Remodel      → new IA, nav, flows, layout rules, copy guide, component rules, wireframes, migration plan
7. Validate     → re-walk the journeys and re-score every task on the remodel; prove it's better
8. (Implement)  → only on request; phase 1 first, hints for moved things, hand to harry-kp-qa-like-a-user after
```

Deliverables: `ux/AUDIT.md` (assets/audit-template.md), `ux/REMODEL.md` (assets/remodel-template.md), `ux/screen-map.json`, `ux/screens/`, `ux/findings.md` (running log — write findings when you see them, never from memory).

## 1. Inventory

Drive the real product; reading routes misses modals, drawers, context menus, keyboard-only surfaces, TUI sub-modes, error states and empty states. Use the drivers from `harry-kp-qa-like-a-user` (Playwright / tmux / pexpect / adb) if you need harness code.

For every screen capture: id, visible title, how you got there (parent + control + key/click), every control (label, what it does/opens, visibility), exits, and **every state** you can reach — empty, loading, error, partial-permission, overflowing data, narrow viewport / 80×24. Screenshot or pane-dump each one into `ux/screens/`. Record in `ux/screen-map.json` (format: `assets/screen-map.example.json`), then:

```bash
python scripts/screen_map.py ux/screen-map.json            # depth tree + click cost per feature
python scripts/screen_map.py ux/screen-map.json --orphans  # hidden-only, orphans, dead ends, duplicates, depth≥3
```

Also collect the **vocabulary** (every noun and verb used in labels, with where it appears), the **component variant inventory** (every distinct button/input/list/modal/toast style — screenshot each variant, grouped by role) and the **copy corpus** (every error, empty-state, tooltip and confirmation string). If source is available, run `python scripts/component_audit.py <src>` for code-level duplicates, hard-coded values that bypass design tokens, kit bypasses and the motion vocabulary. Identify the design system in use (project tokens/kit, a library, a platform HIG, or none). These feed lenses 3, 9, 13, 14, 15.

## 2. Users and tasks

Write 2–3 personas from the product's purpose, README, docs, support material and the inventory itself — a **first-timer**, a **daily core user**, and (if roles exist) an **admin/power user**. For each: what they want, what they know, what device/terminal size, what they're afraid of breaking. Template in `references/personas-and-journeys.md`.

List the top 15–20 tasks in the product's own words, tagged with frequency (daily/weekly/monthly/once), urgency (needed *now* vs. can wait), audience, and emotional stakes (routine / anxious / irreversible). Save as `ux/tasks.md` and `ux/tasks.json`. Frequency × audience is the gravity that should pull a feature to the surface; stakes decide how much reassurance and reversibility it needs.

## 3. Persona journeys

For each persona, walk their top 5 tasks end to end on the real product, narrating in first person as that persona: what they see, what they expect, what they try, where they hesitate, what they feel. This surfaces problems no checklist catches — the moment a first-timer doesn't know which of two similar buttons is "the" one, the moment a daily user has to re-enter a filter for the 40th time. Record each journey in `ux/journeys/<persona>-<task>.md` with a friction point per step: **hesitation**, **wrong turn**, **surprise**, **re-work**, **anxiety**, **delight**. Follow `references/personas-and-journeys.md`.

## 4. The fifteen lenses

Audit every screen through each lens. Each lens file has: what good looks like, specific checks, detection rules, and fix directions. Read all of them once; keep them open while walking screens.

| # | Lens | File | Catches |
|---|---|---|---|
| 1 | Structure & placement | `references/lens-01-structure.md` | buried/hidden/misfiled features, over-nesting, settings dumping ground, wrong object, redundancy, duplicate paths, flow order, dead ends, detours, modal stacks, confirmation spam, nav paradigm mix, inconsistent back |
| 2 | Visual hierarchy & layout | `references/lens-02-visual-hierarchy.md` | primary action not dominant, equal-weight everything, scanning order wrong, spacing/alignment chaos, density mismatched to task, responsive/terminal-size breakage |
| 3 | Copy & microcopy | `references/lens-03-copy.md` | jargon, vague labels, inconsistent verbs, error messages that don't say what to do, tone whiplash, truncation, un-localizable strings |
| 4 | Feedback & system status | `references/lens-04-feedback.md` | silent actions, missing loading/progress, buried status, stale data, no completion confirmation, notifications without context |
| 5 | Errors, recovery & forgiveness | `references/lens-05-errors-recovery.md` | no undo, destructive without naming, data loss on navigate/refresh/expiry, unhelpful errors, no retry, no draft save |
| 6 | Forms & input | `references/lens-06-forms-input.md` | unmarked required, wrong control type, validation timing, defaults, wizard vs single form, keyboard flow, autofill |
| 7 | Onboarding & first run | `references/lens-07-onboarding.md` | no clear first step, unskippable tours, empty product after setup, asks for things not yet needed, no sample data, no "aha" in first session |
| 8 | Accessibility & inclusivity | `references/lens-08-accessibility.md` | keyboard traps, missing names/labels, contrast, color-only meaning, focus order, motion, screen-reader structure, text scaling, terminal colour assumptions, locale/RTL |
| 9 | Cognitive load & consistency | `references/lens-09-cognitive-load.md` | too many choices, memory burden, inconsistent components/icons/positions, modes without indicators, unpredictable behaviour |
| 10 | Trust, safety & ethics | `references/lens-10-trust.md` | dark patterns, unclear pricing/permissions, hidden data use, confusing consent, fake urgency, hard-to-cancel, security theatre, missing reassurance before high-stakes actions |
| 11 | Performance feel & responsiveness | `references/lens-11-performance-feel.md` | perceived slowness, blocking spinners, layout shift, no optimistic updates, no skeletons, long tasks without background/cancel |
| 12 | Platform fit | `references/platform-patterns.md` | web/mobile/desktop/TUI/CLI idioms violated; gestures or keys without visible equivalents; non-native shells |
| 13 | Components & design system | `references/lens-13-components-design-system.md` + `component-decision-table.md` | wrong component for the job (select for 3 options, modal for a page, table for cards…), duplicate/near-duplicate components in UI and code, hard-coded values bypassing tokens, kit not used, missing states, components scattered where there was room |
| 14 | Motion & micro-interactions | `references/lens-14-motion.md` | changes with no motion (rows vanish, panels pop), decorative/slow/looping animation, inconsistent durations/easings, missing pressed/toggle/expand feedback, no reduced-motion, layout-property animation jank, TUI flicker |
| 15 | Simplification & rearrangement | `references/lens-15-simplification.md` | too many elements/steps/settings/nav items; things to remove, merge, hide, or default; screens ordered by ship date not task; the subtractive pass that runs last |

Each finding goes in `ux/findings.md` immediately:

```
UX-023 | S1 | Lens 5 Errors & recovery | "Delete workspace" has no undo and the dialog doesn't name the workspace
screens: settings › workspace    tasks: #14 delete workspace (monthly, admin, irreversible)
user experiences: an admin with three workspaces can't tell which one they're about to destroy
evidence: ux/screens/061-delete-dialog.png
fix: dialog names the workspace, requires typing its name, offers 30-day restore
```

Severity by **who it hurts and how often**, not by how ugly it is:

| Sev | Meaning |
|---|---|
| S1 | Daily/everyone task is hard to find, illogically sequenced, risky, or inaccessible; or any data-loss/dark-pattern finding |
| S2 | Weekly task or first-timer path confusing, slow-feeling, or poorly communicated |
| S3 | Power-user/rare friction; inconsistency that doesn't block; copy nits with real ambiguity |
| S4 | Polish |

Rules for findings: concrete (screen, control, task number, numbers), evidenced (screenshot/pane ref), and phrased as what the *user experiences*, not what the code does. "Settings is messy" is not a finding. "Mute notifications — daily, everyone — sits at Settings › Account › Privacy › Notifications (depth 4, discoverability 1) while Change avatar (once) is on the main profile card" is.

## 5. Score

**Task cost table** — for every task, on the current product: depth, steps, decisions, detours, discoverability (1–5), confirmations, time-to-complete for a first-timer vs. expert, and the mismatch score from `screen_map.py --tasks ux/tasks.json`.

**Lens scorecard** — per lens, 1–5 with a one-line justification and the IDs of the findings that drove it. Use `assets/scorecard.md`. Weight lenses by what this product is: a data tool is weighted toward 2/9/11; a consumer signup funnel toward 3/7/10; a TUI toward 1/9/12.

**Heat map** — screens × lenses grid with S1/S2 counts, so the team sees which screens are rotten everywhere vs. which lenses are weak everywhere. That distinction decides whether the remodel is "rebuild these three screens" or "fix feedback across the whole app".

## 6. Remodel

Design the product top-down. Every lens that scored ≤3 gets a section. Template: `assets/remodel-template.md`.

1. **Principles** (3–5, specific to this product) that justify every decision below.
2. **Information architecture** — sections grouped by intent (3–7 top-level; TUI: status line + primary pane + `?`). Old→new mapping table: every inventoried feature has a home or an explicit removal with reason. Depth follows frequency: daily ≤1, weekly ≤2, rare ≤3, long tail via finder/palette/`--help`.
3. **Navigation model** — one paradigm per surface, one keymap, stable positions, location signal on every screen, consistent back/Esc, a finder for the long tail.
4. **Flows** — each top task redrawn: fewest steps, decisions in natural order (what → where → when → review → confirm), defaults prefilled, irreversible steps previewed, undo instead of confirm. Before/after step counts.
5. **Layout & hierarchy rules** — primary action placement, density per screen type, grid/spacing scale, responsive and terminal-size behaviour. One layout grammar for lists, detail, forms, settings, empty, loading, error.
6. **Copy guide** — vocabulary table (one word per concept), tone, label patterns (verb + object), error-message template (what happened / why / what to do), empty-state template, confirmation template.
7. **Feedback & status model** — where status lives (inline, toast, status strip), what's optimistic, what shows progress, what can run in background with cancel.
8. **Forgiveness model** — what has undo, what has drafts/autosave, what is confirm-by-naming, retention for deleted things, resume after interruption.
9. **Onboarding** — time-to-first-value path, what's asked when, skippable/resumable, sample data, the first "aha".
10. **Accessibility baseline** — keyboard map, focus order, names for every control, contrast tokens, motion/colour preferences, screen-reader landmarks; TUI: works without colour, at 80×24.
11. **Component kit & design-system rules** — the canonical set (one button hierarchy, one input style, one list pattern, one modal/sheet/popover rule, one toast rule, one table/card rule), each with its states and sizes; the **retire list** (every duplicate variant and code component with its keeper and call sites to migrate); the token set (colour, type, spacing, radius, shadow, z-index, motion); which primitives are banned on screens in favour of kit components; the component-choice table applied to every wrong-component finding (old → new, per screen).
11b. **Motion spec** — 3 durations, 3 easings as tokens; per-component table: trigger · motion · duration · easing · reduced-motion behaviour; the list of animations to add (orientation/feedback gaps) and to delete (decorative, slow, looping).
11c. **Subtraction ledger & rearrangement** — every remove / merge / hide / default decision with evidence; per-screen before/after element counts; the rearranged layout for each screen (order by task sequence, group by intent, actions on their objects, stable positions).
12. **Trust** — pricing/permission clarity, consent wording, cancel path, high-stakes reassurance.
13. **Wireframes** — low-fi, structure only: entry screen, each top section, top 3–5 flows, settings, one empty/one error state. HTML mock or ASCII for web/mobile; 80×24 and 120×40 panes + keymap for TUI; `--help` tree + before/after commands for CLI. Use a Design artifact/mockup tool if one is available.
14. **Migration plan** — phases that ship independently with a visible win each; "moved to…" hints for muscle-memory features; what to measure after each phase.

## 7. Validate

Re-walk every persona journey and re-score every task against the remodel (walk the wireframes as if real). Produce the before/after scorecard: task table totals and lens scores. Any top-10 task that got worse is fixed or justified. If the numbers barely move, it isn't a remodel — return to step 6.

Final checks: a first-timer can name the top 3 things the product does from the entry screen alone; no daily task deeper than 1; every old feature has a home or a stated removal; settings contain only preferences; overflow menus ≤5 rare items; one name per action everywhere; every destructive action is undoable or confirm-by-naming; whole primary journey is keyboard-only completable; every screen shows where you are and how to leave; one component per role in UI and in code; every element on every screen traces to a task; every state change that could confuse has motion and every decorative animation is gone; `component_audit.py` shows fewer families with siblings and fewer hard-coded values than before.

## 8. Implement (only when asked)

Phase 1 of the migration plan first. Keep old routes/commands redirecting. Ship the "moved to" hints. Re-drive the top tasks on the real product and confirm the step counts match the remodel. Big restructures behind a flag. Then hand off to `harry-kp-qa-like-a-user` for the bug sweep.

## Rules

- **Map first, opine second.** No findings until the inventory and journeys are done.
- **Frequency decides depth; stakes decide reassurance.** Never flatten for its own sake.
- **Every finding names a user, a task, and a number.**
- **Don't delete silently.** Every cut is listed and justified.
- **Respect platform idioms.** A TUI stays a TUI; a CLI doesn't sprout wizards.
- **Keep the product's domain language**; rename only what's wrong or inconsistent.
- **Record what's good.** The keep-list protects it from the remodel.
- **Time-box.** A mid-size product is a day of auditing; if bigger, report coverage and ask which areas matter.

## Files

- `references/lens-01-structure.md` … `lens-15-simplification.md` — one file per lens; read all during step 4. `component-decision-table.md` is the right-component lookup used by lens 13 and the remodel.
- `references/platform-patterns.md` — lens 12 and the idioms to remodel *into*; read your platform's section in step 6.
- `references/personas-and-journeys.md` — persona template, journey walkthrough protocol, friction taxonomy.
- `scripts/screen_map.py` — depth tree, click cost, orphans/hidden/dead-ends/duplicates, task mismatch scoring.
- `scripts/component_audit.py` — code scan: sibling/duplicate components, near-duplicate files, hard-coded colours/px/z-index/shadows/radii, inline styles, components living in pages, raw primitives bypassing the kit, motion durations/easings in use.
- `assets/screen-map.example.json`, `assets/scorecard.md`, `assets/audit-template.md`, `assets/remodel-template.md`.
