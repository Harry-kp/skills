# Lens 10 — Trust, safety & ethics

**Good looks like:** the user always knows what the product will do with their money, data, and actions before it does it; nothing is designed to trick, pressure, or trap; high-stakes moments get reassurance; leaving is as easy as joining. Trust is a UX property — a product that feels sneaky gets abandoned even when it works.

## Checks

**Dark patterns (each one found is at least S1)**
- *Fake urgency/scarcity*: countdowns, "3 people viewing", "only 2 left" without basis.
- *Confirmshaming*: decline buttons worded to guilt ("No, I don't want to save money").
- *Roach motel*: easy to subscribe/opt-in, hard to cancel/opt-out (hidden, multi-step, phone-only, retention loops).
- *Sneak into basket / default opt-in*: pre-ticked add-ons, newsletters, data sharing, auto-renew not stated upfront.
- *Misdirection / visual interference*: the option the business wants styled as primary, the user's likely choice styled as a link or greyed; "Accept all" vs tiny "Manage".
- *Trick questions / double negatives* in consent and settings.
- *Nagging*: repeated prompts after dismissal; "remind me later" with no "never".
- *Forced continuity*: trial → paid without a clear reminder before charging.
- *Obstruction*: export/delete-account buried or requiring support.
- *Disguised ads / fake notifications* that are promotions.
- *Drip pricing*: fees revealed at the last step.

**Clarity before commitment**
- Pricing: total, currency, billing cadence, renewal terms, what happens at trial end — visible before the pay button. Plan comparison honest about limits.
- Permissions (OAuth, device permissions, integrations): what is accessed, why, and what happens if declined; requested at the moment of need, not at install.
- Data: what's collected, where it's visible to others (public/team/private indicators on content), how to export and delete. Privacy settings findable and plainly worded.
- Sharing: before sharing/publishing, show who will see it; links indicate their audience; "public" is never the silent default.
- Emails/notifications: say what you'll send and how often; one-click unsubscribe per category.

**High-stakes reassurance**
- Money, deletion, sending to others, publishing, changing access: preview + explicit confirmation naming the consequence + undo/retention where possible (lens 5).
- Security actions (password change, 2FA, API keys, sessions): clear state ("2FA on since…"), recovery paths, what each key can do, last-used timestamps.
- Show evidence of safety where it matters: "Saved", "Encrypted", "Only you can see this", "Backup completed at…" — but no security theatre (padlocks and badges that mean nothing).

**Honesty of the interface**
- Progress bars progress; "loading" ends; counts are real; "free" is free; AI/automated content labelled; estimates labelled as estimates; search results not secretly ranked by promotion.
- Errors admit fault plainly rather than blaming the user.
- Status page / known-issues link reachable when things break.

**Control**
- User can see and change everything the product has decided for them (defaults, auto-settings, recommendations).
- Automation/AI features: show what will happen, allow review before action, allow turning off.
- Account: export data, delete account, see active sessions, revoke access — all self-serve and findable.

**Consent and legal**
- Cookie/consent flows: reject as easy as accept; no pre-ticked boxes; granular where required; preferences re-editable.
- Terms/privacy links where decisions are made, not only in a footer.

**Vulnerable contexts**
- Minors, health, finance, safety: extra plain-language explanation, no gamified pressure, clear escalation/help paths.

**Content moderation / community**
- Report, block, mute findable on the content itself; outcomes communicated.

## Detection
- Walk signup → trial → upgrade → cancel → delete account end to end as the first-timer, counting steps and reading every dialog.
- Screenshot every pricing, consent, permission, and sharing dialog; apply the dark-pattern list.
- Compare the effort of opt-in vs opt-out for every switch.
- Read every default; ask "whose interest does this default serve?"

## Fix directions
- Symmetric effort for in/out; honest defaults; consequence-first dialogs; pricing/permissions/privacy explained at the decision point in plain words; self-serve export/delete/cancel; label automation; strip anything on the dark-pattern list. These are usually small UI changes with outsized trust impact — ship them in phase 1.
