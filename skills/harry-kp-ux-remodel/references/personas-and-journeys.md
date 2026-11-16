# Personas & journey walkthroughs

Checklists find what's wrong with screens. Journeys find what's wrong with *using* them — the friction between screens, the moment of hesitation, the thing the user didn't know they needed to know. Do both.

## Personas (2–3, no more)

Write each in ten lines. Derive from the product's purpose, docs, support material, pricing page, and the inventory (features exist because someone wanted them). Don't invent demographics; invent *situations*.

```
## Persona: Maya — first-timer
Goal today:      see whether this tool can replace her spreadsheet for tracking vendor invoices
Knows:           spreadsheets, email; has never used a tool like this
Doesn't know:    the product's vocabulary ("workspace", "entity"), that import exists
Device/context:  laptop at work, 15 minutes between meetings, slightly skeptical
Fears:           wasting time; entering data she can't get back out; being charged
Success:         one real invoice tracked and a sense of how a month would look
Will quit if:    she can't tell what to do first within ~2 minutes, or is asked for a card
```

Standard trio: **first-timer** (no knowledge, low patience, evaluating), **daily core user** (knows the product, repeats 5 tasks, wants speed and fewer clicks, has muscle memory the remodel must respect), **admin / power user** (rare but high-stakes tasks: permissions, billing, bulk operations, integrations, deletion). Add a **mobile-only** or **assistive-tech** persona when relevant.

## Journey protocol

For each persona, their top 5 tasks (from `ux/tasks.md`). From a clean, persona-appropriate state (first-timer: nothing; daily: realistic data volume; admin: multiple teams), drive the real product and narrate **in first person, present tense** as the persona. Do not use your knowledge of the product; use only what is on screen.

Per step record:

| Step | Screen | I see | I expect | I do | What happened | Friction | Feel |
|---|---|---|---|---|---|---|---|

**Friction taxonomy** (tag each step with any that apply):
- **Hesitation** — paused to work out which control / what a label means / whether it's safe
- **Wrong turn** — chose the wrong thing and had to back out
- **Surprise** — something happened that wasn't expected (navigation, data change, prompt)
- **Re-work** — had to re-enter, re-filter, re-find, re-select something already done
- **Dead end** — no obvious way forward
- **Anxiety** — unsure whether an action is reversible / what it costs / who sees it
- **Blind wait** — waiting with no indication of progress or outcome
- **Lookup** — had to leave the product (docs, search, support) to continue
- **Delight** — something was easier or nicer than expected (record these; they go on the keep-list)

**Feel** is one word: confident / neutral / confused / anxious / frustrated / pleased.

End each journey with: steps taken vs. minimal possible, minutes, number of frictions by type, the single worst moment, and a one-line "what I'd want instead".

## Scenario variants worth running

- First-timer on a phone / in an 80×24 terminal.
- Daily user with 500+ items and three active filters, mid-task interrupted by a session expiry.
- Admin deleting something that other people depend on.
- A user who hits an error on step 3 and must recover.
- An invited collaborator arriving via link.
- A returning user after 30 days.

## Turning journeys into findings

Every Hesitation/Wrong turn/Dead end/Re-work/Anxiety/Blind wait at a step becomes (or attaches to) a finding, tagged with the lens that explains it. Journeys also produce the **before** column of the task cost table (steps, minutes, friction count) that the remodel must beat; re-run the same journeys on the wireframes for the **after** column.
