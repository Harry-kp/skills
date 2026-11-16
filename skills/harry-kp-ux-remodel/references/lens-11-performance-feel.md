# Lens 11 — Performance feel & responsiveness

**Good looks like:** the product feels instant for common actions, never blocks the user while it works, shows something useful while loading, and doesn't jump around. Perceived speed is a UX design decision as much as an engineering one; measure it from the user's chair.

## Checks

**Response budgets (perceived)**
- Local interactions (open menu, toggle, type, select, navigate between cached views): <100 ms, no spinner.
- Simple server actions (save, load a list): <1 s, with pressed state; skeleton if longer.
- Heavy actions (search over large data, report, import, export): progress, cancel, background.
- App launch/first paint: something meaningful <2 s (web/mobile); TUI/CLI startup <300 ms or shows what it's loading.

**Loading patterns**
- Skeletons that match the final layout over blank screens or centred spinners; content streams in as it arrives (list first, counts later).
- No full-page block for partial updates; the rest of the UI stays usable.
- Optimistic updates for low-risk local mutations (toggle, reorder, rename) with rollback on failure.
- Prefetch the obvious next screen (hover/focus on nav, next page of a list).
- Caching: returning to a list is instant; data revalidates in the background with a freshness indicator.

**Stability**
- No layout shift: images/ads/async content reserve space; fonts don't swap sizes; late banners don't push content; TUI redraws don't flicker or lose scroll position.
- No input lag: typing in search/filters stays smooth (debounced requests, not debounced keystrokes).
- Scrolling smooth on long lists (virtualisation); pagination or infinite scroll with position indicator.

**Blocking and waiting**
- No modal spinners for anything >2 s; long jobs move to background with a status entry and completion notification.
- Cancel available for anything >5 s; interrupting leaves a consistent state.
- Retry with backoff on transient failure, shown to the user ("Reconnecting… retrying in 5 s").

**Offline and poor networks**
- Clear offline indicator; reads from cache; queues writes with visible pending state; reconciles and reports conflicts on reconnect.
- Slow 3G: critical path still usable; images lazy; no giant bundles before first interaction.

**Resource feel**
- Mobile: no battery/thermal drain from polling; background refresh sensible.
- TUI: no busy-wait repaints; responsive under large data (10k rows) with lazy rendering.
- CLI: streaming output for long operations; `--quiet`/`--progress` options; no 3-second import before `--help` prints.

**Perceived vs. actual**
- Where actual speed can't improve, improve perception: show progress with steps, explain what's happening, do the slow part after the user has moved on, and never show a spinner with no words for >1 s.

## Detection
- Instrument the Playwright/tmux walkthrough with timestamps per action; log anything over budget.
- Lighthouse / Web Vitals (LCP, INP, CLS) on key screens; throttle CPU and network and repeat the top 5 tasks.
- Seed 5 000 items and redo list/search/scroll tasks.
- Watch for spinners without text, blank screens, layout jumps, disabled UI during background work.

## Fix directions
- Feedback/loading model in the remodel: skeletons, streaming, optimistic updates, background jobs with status strip, cancel/retry rules, offline queue, virtualised lists, freshness indicators. List the engineering tickets separately from the design changes so both teams can act.
