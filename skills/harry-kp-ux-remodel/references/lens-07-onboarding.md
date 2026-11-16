# Lens 7 — Onboarding & first run

**Good looks like:** a new user reaches their first real result ("aha") in minutes, is asked only what's needed to get there, can skip or return to any setup, and never faces an empty product with no idea what to do. Onboarding guides toward doing, not toward reading.

## Measure first: time-to-first-value
From a clean state, as the first-timer persona: count steps, screens, fields, decisions, and minutes until the user has done the one thing the product is for (sent the first message, run the first query, tracked the first task). Write this number down. The remodel must lower it.

## Checks

**Arrival**
- Landing/launch states what the product does in one sentence and shows one obvious start action.
- Sign-up asks for the minimum (email + password, or SSO); everything else later. No credit card before value unless the business model truly requires it — and then say why.
- Verification doesn't dead-end: "check your email" screen offers resend, change-email, and keeps the session when they come back.

**First-run setup**
- Asks only for things needed to get to first value, in dependency order, with defaults and skip on everything non-essential.
- Progress shown (step n of N); back works; data persists if interrupted; resumable from settings or a banner later.
- Role/team/preference questions that only affect later features are deferred.
- CLI: `init` writes a sane config with comments; works with zero questions when flags are given; TUI: first launch opens on the primary view with a one-line hint, not a config wizard.

**First screen after setup**
- Not empty: sample data, a template, a demo project, or a prominent "create your first X" with a two-line explanation of why.
- The first task is suggested and one click away; the UI isn't hidden behind a tour.
- Empty states throughout the product teach (what goes here, how to add it) — they are onboarding for every section.

**Guidance style**
- Tours are opt-in, skippable at any step, dismissable permanently, and don't cover the control they describe. Coach-marks ≤3 at a time.
- Checklists ("Get started: 3 of 5 done") work better than tours for multi-step setup; they persist and dismiss when done.
- Contextual hints appear at the moment of relevance (first time opening a complex screen), once.
- Help is always reachable (`?`, F1, Help menu, `--help`); the shortcut/keymap list is discoverable in the first session.

**Progressive feature introduction**
- Advanced features reveal when the user has a reason (after 10 items, suggest filters; after a second project, show the switcher), not all at signup.
- Upgrade/paywall prompts come after value, in context, and say precisely what unlocks.

**Returning after a gap**
- A user back after weeks gets a sensible landing (what changed, what's waiting), not a re-run of onboarding and not a wall of stale notifications.

**Second user / invited user**
- An invitee lands directly in the thing they were invited to, with the inviter's context, not on a generic signup.

**Offboarding (the mirror)**
- Cancel/leave/delete account is findable, clear about consequences, and completes without a phone call.

## Detection
- Reset to clean state; walk as the first-timer persona narrating confusion; time it; screenshot every step.
- Try to skip everything. Try to come back to what you skipped.
- Delete all data and look at every empty state.
- Invite yourself as a second account.

## Fix directions
- Design the first session as a single path to first value: minimal signup → one setup question that matters → first object created (or sample provided) → first result → optional checklist for the rest. Replace tours with teaching empty states and a persistent getting-started checklist.
