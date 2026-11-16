# Lens 14 — Motion, animation & micro-interactions

**Good looks like:** motion explains change — where something came from, where it went, what's related — and gives instant tactile feedback on input. It is fast, consistent, from a small vocabulary, and disappears entirely for users who prefer reduced motion. Nothing moves for decoration; nothing changes without motion when the change would otherwise be confusing.

Both failure modes are findings: **no motion** where the user loses track (a row vanishes, a panel pops into existence, a sort reshuffles instantly), and **too much / wrong motion** (slow fades on every click, bouncing icons, parallax, animations that block input).

## Checks

**Purpose — every animation answers one of these, or it goes**
- *Orientation*: where did this come from / go to? (sheet slides from its edge; deleted row collapses; new item highlights briefly)
- *Continuity*: is this the same thing I was looking at? (shared element between list and detail; tab underline slides)
- *Feedback*: did my input register? (pressed state, ripple, toggle thumb travel, checkbox tick draw)
- *Status*: is something happening? (progress bar, skeleton shimmer, pulsing dot for live)
- *Attention*: look here, once (error shake, badge pop, success check) — never looping.

**Timing**
- Micro feedback 100–150 ms; element enter/exit 150–250 ms; panels/sheets 200–300 ms; large layout transitions ≤400 ms. Anything longer feels slow; anything shorter than ~80 ms isn't perceived as motion.
- Exits faster than enters. Ease-out for entering, ease-in for leaving, ease-in-out for moving in place; no linear for UI, no springs on everything.
- Motion never delays the *result*: a save confirms immediately; the animation accompanies, it doesn't gate. Input is never blocked during a transition.
- Stagger lists only for first appearance, ≤50 ms per item, capped so the 30th item doesn't arrive 1.5 s late.

**Consistency — the motion vocabulary**
- One duration/easing token set (e.g. fast/base/slow + standard/enter/exit easings); every animation uses them. Count distinct durations in CSS/JS; more than ~5 is a smell.
- Same component animates the same way everywhere (all sheets slide, all modals fade+scale, all toasts from the same edge).
- Direction is meaningful and consistent: forward navigation slides one way, back the other; sheets come from the edge they're anchored to.

**Micro-interactions worth having (and checking they exist)**
- Buttons: hover, pressed, loading (spinner replaces label, width preserved), success tick where useful.
- Toggles/checkboxes: animated state change.
- Inputs: focus ring transition, validation state change, character-count colour shift.
- Lists: insert/remove/reorder animate; selection highlight; drag ghost and drop indicator.
- Navigation: active indicator moves; page transition subtle.
- Notifications/toasts: enter from one edge, stack, exit; progress for auto-dismiss.
- Expand/collapse: height animates, content doesn't jump; chevron rotates.
- Scroll: smooth scroll-to for "jump to"; sticky headers transition; no scroll-jacking.
- Empty→first item: celebrate once, subtly.
- TUI: cursor/selection move is instant; progress bars and spinners animate at ≤10 fps; transitions are none — in a terminal, instant and stable beats animated. Flicker on redraw is the TUI motion bug.

**Accessibility and performance**
- `prefers-reduced-motion`: all movement becomes instant or opacity-only; parallax, auto-play, and looping animation stop. Test it.
- No flashing >3 Hz; no large full-screen movements that could cause discomfort; no motion-only meaning (lens 8).
- Animate transform/opacity only (compositor), not layout properties (width/top/margin); no janky frame drops on mid-range devices; check with DevTools performance recording on the heaviest screen.
- No animation on first paint that delays content (hero fade-ins that hide the page for a second).

**Anti-patterns (findings)**
- Decorative loops (floating blobs, pulsing CTAs, animated backgrounds).
- Every button bouncing/wiggling on hover.
- Modal/panel appearing with no transition from nowhere; row deletion with no collapse.
- Skeletons that don't match the final layout (content jumps when it loads).
- Spinners on every action including instant ones.
- Animations that replay on every re-render or route change.
- Auto-playing carousels/videos.
- Different easing/duration on near-identical components.

## Detection
- Record video of the Playwright walkthrough (`record_video_dir`); scrub for pops, jumps, and slow fades.
- Grep CSS/JS for `transition`, `animation`, `duration`, `ease`, `keyframes`, `framer-motion`, `react-spring`; list distinct durations and easings (`component_audit.py` reports them).
- Toggle reduced-motion emulation (`page.emulate_media(reduced_motion="reduce")`) and re-walk key screens.
- DevTools performance recording on the heaviest interactions; watch for layout thrash.
- TUI: capture-pane at 20 fps during redraws to catch flicker and partial repaints.

## Fix directions
- Motion token set (3 durations, 3 easings) and a per-component motion spec in the remodel's component rules; add the missing orientation/feedback animations; delete decorative ones; implement reduced-motion branch globally; move animations to transform/opacity. Write it as a table: component · trigger · motion · duration · easing · reduced-motion behaviour.
