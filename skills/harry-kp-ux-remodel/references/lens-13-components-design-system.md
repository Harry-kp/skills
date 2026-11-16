# Lens 13 — Component correctness, deduplication & design-system adherence

**Good looks like:** every UI element is the *right* component for its job, there is exactly one implementation of each component, every screen is built from the same kit using the same tokens, and the kit follows the platform's design language (or the project's own design system) rather than one-off inventions.

This lens works at two levels: **what the user sees** (screenshots) and **what the code contains** (component files). Do both — users feel duplicate components as inconsistency; developers pay for them as bugs fixed twice.

## A. Right component for the job

Use `references/component-decision-table.md`. For every element in the inventory ask: what is the user doing here (choose one of few / choose one of many / choose several / enter value / trigger action / navigate / view collection / view one thing / confirm / be informed)? Then check the component matches. Common wrong choices:

- **Select/dropdown for ≤5 options** → radios or segmented control (all options visible, one tap).
- **Radios for >7 options** → searchable select or list.
- **Checkbox used as an instant setting** → switch/toggle (checkboxes imply "save later").
- **Toggle inside a form that needs Save** → checkbox.
- **Modal for content that needs the page behind it** (compare, copy from, long forms) → side panel/sheet or inline expansion or a dedicated page.
- **Dedicated page for a 2-field edit** → inline edit or popover.
- **Tabs with 1 or 2 items**, or tabs whose contents must be compared → sections on one page.
- **Accordion hiding the thing most users came for** → expanded by default or no accordion.
- **Table for non-tabular content** (cards with one column of text) / **cards for tabular data** (users need to compare numbers across rows) → swap.
- **Carousel for important content** → list; carousels hide everything after slide 1.
- **Links styled as buttons / buttons styled as links** → by semantics: button = action, link = navigation.
- **Text input for a date, colour, number, phone** → specialised input.
- **Toast for errors needing action** → inline/banner that persists; **banner for trivial success** → toast.
- **Tooltip holding essential info** → visible helper text.
- **Breadcrumbs on a flat app / none on a deep one.**
- **Icon-only buttons for non-universal actions** → icon + label.
- **Hamburger on desktop with 4 nav items** → visible nav.
- **Infinite scroll where users need to reach the footer or a known position** → pagination.
- TUI: **y/N prompt for a reversible action** → do it + undo; **modal dialog where a status-line message suffices**; **free-text prompt where a filterable list exists**; **separate screen for a one-line setting** → `:set`.
- CLI: **interactive prompt where a flag belongs**; **subcommand where a flag belongs** (and vice versa for distinct verbs).

## B. Deduplication (visual)

Build the **component variant inventory**: screenshot every distinct rendering of buttons, inputs, selects, checkboxes/toggles, tables, lists/cards, modals/sheets/popovers, toasts/banners, tabs, nav items, badges, avatars, empty/loading/error states, TUI panes/legends/prompts. Group by role. Any role with more than its intended variants (e.g. primary/secondary/tertiary/destructive for buttons) is a finding, per extra variant, with screenshots side by side.

Also look for **near-duplicate patterns** built differently on different screens: two "item lists" with different row layouts, two "filter bars", two "settings rows", two "confirm dialogs". These are the ones that feel wrong even when each is fine alone.

## C. Deduplication (code)

Run `python scripts/component_audit.py <src-dir>`. It reports:
- Component definitions whose names collide or are suspicious siblings (`Button`, `Btn`, `PrimaryButton`, `ButtonNew`, `Modal` vs `Dialog`, `Select` vs `Dropdown`).
- Files with near-identical structure (normalised markup hash) — likely copy-pasted components.
- Hard-coded colours, font sizes, spacing, radii, shadows, z-indexes and durations that bypass tokens; counts per file.
- Inline style blocks and one-off CSS classes.
- Components defined inside pages/screens rather than in the shared kit.
- Imports of raw HTML/widget primitives on screens where a kit component exists for the same thing (e.g. `<button>` when `Button` exists; `<input type="checkbox">` when `Switch` exists).

Then read the top hits. For each duplicate decide the keeper (the one in the kit, or the one used most) and list the call sites to migrate. Record as a finding with the file paths.

## D. Design-system adherence

Identify what the system *is*: the project's own (tokens file, `components/ui`, Storybook, Figma), a library (Material, Radix/shadcn, Ant, Chakra, Fluent, Tailwind UI, Textual/ratatui widgets, GNOME HIG, Apple HIG), or none. If none, the remodel defines a minimal one (§13 of the remodel).

Check against it:
- **Tokens:** colours, type scale, spacing scale, radii, shadows, motion durations/easings come from tokens; count violations (script); dark mode uses the same tokens.
- **Kit usage:** screens compose kit components; custom components exist only where the kit has no fit, and then they're added to the kit, not left in a page.
- **Variants and states:** each component implements the system's states (hover, focus, active, disabled, loading, error, selected) — missing states show up as inconsistency.
- **Density and sizing:** component sizes (sm/md/lg) used consistently by context; not three button heights on one screen.
- **Layout primitives:** grid/stack/inline spacing from the system, not ad-hoc margins.
- **Iconography:** one icon set, one size scale, one stroke weight.
- **Platform language:** follows HIG/Material/GNOME/terminal conventions where the system defers to them (navigation patterns, dialogs, pickers, gestures, key bindings).
- **Documentation drift:** the system says one thing (Storybook/Figma), the product does another.

## E. Composition and arrangement on the screen

Beyond choosing the right component, check how components sit together:
- Order of elements matches task order (filters above list, actions near what they act on, primary action at the end of the reading path).
- Related controls grouped (toolbar), not scattered across the page.
- Actions that belong to an item are on the item; actions that belong to the collection are on the collection header; actions that belong to the app are in the shell.
- Repeated structures (rows, cards) align their internal elements identically.
- Nothing sits where it is only because there was room.

## Detection summary
- Screenshot inventory by role → variant counts.
- `component_audit.py` → code duplicates and token violations.
- Decision table pass over every element → wrong-component list.
- Compare against the system's docs/Storybook if present.

## Fix directions
- One kit, one token set, one variant per state; delete duplicates and migrate call sites (list them); replace wrong components per the decision table; move page-local components into the kit; add missing states; write the component rules section of the remodel with the "retire list" and the keeper for each role.
