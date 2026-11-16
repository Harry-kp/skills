# Lens 2 — Visual hierarchy & layout

**Good looks like:** on every screen the eye lands on the title, then the one thing most people came to do, then the content, then secondary actions — in that order, without reading. Related things sit together; unrelated things are separated. Density matches the task (dense for scanning tables, airy for decisions). The layout survives narrow widths and small terminals.

## The five-second test (do this on every screen)

Look at the screenshot for five seconds, look away, write down: what is this screen, what is the main action, what's the most important information. If you can't, that's a finding. Then do it at phone width / 80×24.

## Checks

**Primary action dominance**
- Exactly one visually dominant action per screen (filled button, accent colour, first position, bold key in a TUI legend). Two dominant buttons = user hesitates. Zero = user hunts.
- The dominant action is the one the task table says is most frequent on this screen — not "Delete" styled like "Save".
- Destructive actions are visually subordinate and physically separated from the primary.

**Scanning order**
- Title → status/context → primary content → actions follows the reading direction (left-to-right/top-to-bottom; mirrored for RTL).
- Related controls are grouped with whitespace or a container; group labels say what the group is.
- Lists: the column users scan first (name/title) is first and widest; numbers right-aligned; dates in one consistent format.
- Forms: one column unless fields are genuinely paired; labels above (or beside with consistent alignment); submit at the end in reading order.

**Weight and emphasis**
- No more than 3 text sizes and 2 weights per screen; headings are headings, not just bigger body.
- Colour carries one meaning each (danger, success, link, selected). Accent colour isn't sprayed on everything.
- Badges/counters only where numbers drive decisions.
- Icons have labels unless universally known (search, close, settings) — and even then on first-level nav.

**Spacing, alignment, density**
- Consistent spacing scale (e.g. 4/8/16/24/32); things that are 13px apart in one place and 17px in another look broken even if nobody can say why.
- Edges align: labels, inputs, buttons, table columns on a shared grid.
- Density matches the job: data-review screens dense, decision screens sparse, settings scannable with section headers.
- Long content has a maximum line length (~70–90 chars) for reading; tables may go wide with horizontal scroll contained.

**Responsiveness / terminal size**
- Phone width: no horizontal scroll, tap targets ≥44pt, primary action reachable by thumb, tables collapse to cards or allow contained scroll.
- Tablet: doesn't just stretch phone layout to 1024px.
- Wide desktop: content doesn't stretch to 2400px lines; sensible max-width.
- TUI at 80×24: everything essential visible; at 120×40: adds a pane, doesn't rearrange the key model. Long strings truncate with `…`; wide (CJK/emoji) chars don't misalign columns.
- Zoom 200%: no clipped controls.

**States look like states**
- Selected, hovered, focused, disabled, loading are distinguishable from each other and from default.
- Empty, loading, error states share the content area's layout so the screen doesn't jump between them.

## Detection
- Screenshot each screen; mark primary action with a box; count dominant actions.
- Overlay a grid or measure spacing values in dev tools; list the distinct spacing/font-size values used — more than ~8 is a smell.
- Component inventory: screenshot every button variant across the app; more than 3 styles per role is a finding.
- Resize passes at 375px, 768px, 1920px / 80×24, 120×40, 40×12.

## Fix directions
- Define a type scale, spacing scale, colour roles, button hierarchy (primary / secondary / tertiary / destructive) once; apply everywhere.
- One layout template per screen type (list, detail, form, settings, dashboard, wizard, empty, error).
- Move primary action to the consistent position for its template; demote everything else.
- Group and label; separate destructive.
