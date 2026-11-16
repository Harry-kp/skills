# UX Audit — [Product]

**Date:** YYYY-MM-DD  **Build:** abc1234  **Platforms:** web / TUI / mobile  **Driven via:** Playwright / tmux / …
**Screens inventoried:** N (states: N)  **Controls:** N  **Copy strings:** N  **Component variants:** N  **Tasks scored:** N  **Journeys run:** N

## 1. Verdict
Three sentences: what the product is trying to be, where its experience fights that, the single biggest change that would help. Then the overall score and the three weakest lenses.

## 2. Who uses it and what for
Personas (short) and the task list with frequency / audience / stakes. Time-to-first-value measured: N min, N steps.

## 3. Scorecard
Paste `assets/scorecard.md` filled: lens scores, heat map, task cost (before column).

## 4. Screen map
`screen_map.py` tree output; hidden entries ⚠; depth ≥3 marked. Orphans / hidden-only / dead ends / duplicates from `--orphans`.

## 5. Journey highlights
Per persona: worst moment (with screenshot), friction counts by type, one quote in the persona's voice. Link to full journeys in `ux/journeys/`.

## 6. Findings
Ordered S1 → S4, grouped by lens. Format:

### UX-001 · S1 · Lens 1 Structure / Buried frequent action · [title]
- **Screens:** …  **Tasks hurt:** #1 (daily, everyone) depth 4 steps 5 disc 1
- **User experiences:** plain language, one or two sentences
- **Evidence:** `ux/screens/014-….png`; journey `maya-mute.md` step 6 (hesitation, anxiety)
- **Fix direction:** …

## 7. Vocabulary & component inventory
Synonym table (concept → labels used → chosen term). Component variants per role with screenshots and the keeper. `component_audit.py` summary: sibling families, near-duplicate files, hard-coded values, kit bypasses, motion vocabulary. Wrong-component list (element · screen · current · should be, from the decision table).

## 7b. Motion
Missing motion (confusing changes), decorative/slow/looping animation, durations/easings in use, reduced-motion status.

## 7c. Simplicity counts
From `assets/scorecard.md`: nav items, screens, settings, elements per screen, steps per task — with remove/merge/hide/default candidates.

## 8. Hidden features
| Feature | Only reachable via | Who needs it | Freq | Proposed home |

## 9. Copy that needs rewriting
Table: screen · element · current · problem · proposed (full list in `ux/copy-rewrite.csv`).

## 10. Dark patterns & trust issues
List, even if empty ("none found" is a real result).

## 11. What's right (keep-list)
Including every Delight from the journeys.

## 12. Not covered
Surfaces/roles/devices not reached and why.
