# Lens 8 — Accessibility & inclusivity

**Good looks like:** the whole product works by keyboard alone, by screen reader, with large text, without colour, with reduced motion, on a slow phone, in another language and reading direction, and in a monochrome 80×24 terminal. Accessibility problems are usability problems for everyone under stress, in sunlight, with one hand, or in a hurry.

Target WCAG 2.2 AA as the baseline; these checks are the subset that shows up most in structural audits. Run an automated pass (axe/Lighthouse via Playwright) *and* do the manual passes — automation finds ~30%.

## Checks

**Keyboard**
- Every interactive element reachable with Tab/Shift-Tab (or TUI keys); order follows visual order; nothing requires a mouse (hover menus, drag-only reordering, double-click-only).
- Focus visible everywhere (not removed by CSS); focus moves logically after actions (into opened dialog, back to trigger on close, to first error on submit, to new item after creation).
- No traps: can leave every widget, modal, picker, and embedded editor with Esc/Tab.
- Shortcuts: don't collide with browser/AT/terminal multiplexer keys; single-key shortcuts can be disabled; documented.
- Skip link to main content on web; landmarks (header/nav/main/aside) present.

**Names, roles, states (screen readers)**
- Every control has an accessible name that matches its visible label; icon buttons have names; images have alt (or are decorative).
- Correct roles (button is a button, not a div with onclick); custom widgets expose state (expanded, selected, checked, pressed, invalid, busy).
- Headings form an outline (one h1, no skipped levels); lists are lists; tables have headers.
- Dynamic changes announced (live region for toasts, errors, search result counts, progress).
- Forms: label associated, error linked via describedby, required announced, group legends.

**Vision**
- Contrast ≥4.5:1 text, ≥3:1 large text and UI parts/focus rings; check in dark mode too.
- Colour never the only signal: status, errors, selection, links, charts get icon/text/pattern too.
- Text scales to 200% without loss; layouts reflow at 320px without horizontal scroll; no fixed pixel heights that clip.
- Legible type size (≥16px body on web, ≥14sp mobile); line length and spacing readable.
- TUI: works with 16 colours and with none (`NO_COLOR`, monochrome); selection shown by reverse video/marker not only colour; no information in colour-only diffs.

**Motion and timing**
- Respects prefers-reduced-motion; no auto-playing carousels/animations without pause; no flashing >3 Hz.
- No time limits without warning and extension (session timeouts preserve work); no content that disappears before it can be read (toasts with actions persist).

**Motor and touch**
- Targets ≥44×44 pt mobile, ≥24 px web, spaced; no precision-only gestures (pinch, multi-finger, long-press) without alternatives; drag has a keyboard/menu alternative; undo for accidental actions.
- Single-pointer and one-handed completion of primary tasks on phone.

**Cognition**
- Consistent navigation and naming (lens 9); plain language (lens 3); errors with recovery (lens 5); no memory burden (codes to retype, info only shown earlier).
- Help and instructions where needed; progress indicated; autosave.

**Language, locale, direction**
- Language attribute set; translatable strings; dates/numbers/currency localised; RTL layout mirrors correctly; works with longer strings; no idioms that don't translate in critical copy.
- Names: allows non-Latin, single-name, long names; no forced "first/last" where not needed; pronouns/titles optional.
- Inclusive defaults in forms (gender, country, phone formats).

**Assistive-tech specific**
- Voice control: visible labels match accessible names so "click Save" works.
- Switch access: logical scan order (equals keyboard order).
- Screen magnifier: focus/hover content appears near the trigger, not off-screen.

## Detection
- Automated: `axe-core` via Playwright on every screen; Lighthouse accessibility; contrast checker on tokens.
- Manual: keyboard-only completion of every top task; screen-reader pass on 3–5 key screens (VoiceOver/NVDA or the aria snapshot as proxy); 200% zoom; greyscale filter; reduced-motion; `NO_COLOR` + `TERM=xterm` (no 256 colours) for TUI; a fake-RTL or 1.3× string-length pass.

## Fix directions
- Accessibility baseline in the remodel: semantic components with names/roles/states built in; keyboard map and focus management rules; colour tokens meeting contrast in both themes; motion tokens respecting preference; touch-target rules; localisation-ready strings. Fix at the component level so every screen inherits it.
