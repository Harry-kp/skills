# UX Remodel — [Product]

Based on `ux/AUDIT.md` (date, overall score N/5). Every inventoried feature appears in §3; nothing is dropped silently. Sections for lenses that scored ≥4 may be one paragraph; lenses ≤3 get full treatment.

## 1. Design principles
3–5 lines specific to this product; every decision below should trace to one.

## 2. Information architecture
Top-level sections (3–7; TUI: status line + primary pane + `?`), one line each on what lives there and why a user goes there. Depth budget: daily ≤1, weekly ≤2, rare ≤3, long tail via finder.

## 3. Old → new feature map
| Old path | Feature | New home | Depth old → new | Note / "moved to" hint / REMOVED + reason |

## 4. Navigation & wayfinding
Shell; location signal; back/Esc semantics; finder (palette / search / `--help`); keymap table per view (TUI/desktop) — same key, same meaning everywhere.

## 5. Flows (top tasks)
Per task: before (N steps) → after (N steps), decision order rationale, what's prefilled, where undo/preview sit.

## 6. Layout & hierarchy rules
Screen templates (list, detail, form, settings, dashboard, wizard, empty, loading, error) with primary-action position, density, spacing/type scale, responsive & terminal-size behaviour.

## 7. Copy guide
Vocabulary table (one term per concept); tone; label patterns; error template (what · why · what to do · where); empty-state template; confirmation template; number/date/plural rules. Rewrite table: screen · element · before · after.

## 8. Feedback & status model
Pressed states; optimistic vs confirmed; skeletons; progress+cancel thresholds; background jobs & status strip; toast rules (position, duration, undo); freshness indicators; mode indicators.

## 9. Forgiveness model
What has undo; trash & retention windows; drafts/autosave; confirm-by-naming list; resume-after-interruption rules; conflict handling.

## 10. Forms & input rules
Label position, required convention, control-type mapping, validation timing, error placement, when to step, keyboard flow, defaults/prefill policy. Per-form changes: fields removed/reordered/moved to later.

## 11. Onboarding
Time-to-first-value path (target N min / N steps vs. current); what's asked when; skip/resume; sample data; getting-started checklist; teaching empty states; progressive feature introduction; returning-user landing; invitee landing.

## 12. Accessibility baseline
Keyboard map & focus rules; names/roles/states per component; contrast tokens (both themes); motion & colour preferences; touch targets; landmarks/headings; localisation readiness; TUI monochrome/80×24 guarantee.

## 13. Component kit & design-system rules
Design system adopted/defined (tokens: colour, type, spacing, radius, shadow, z-index, motion). Canonical component set per role with states and sizes. **Retire list**: duplicate variant/code component → keeper → call sites. **Wrong-component swaps**: screen · element · old → new (from the decision table). Banned raw primitives on screens. Icon vocabulary; position rules; behaviour rules (same key/gesture ⇒ same result).

## 13b. Motion spec
Duration/easing tokens. Table: component · trigger · motion · duration · easing · reduced-motion. Animations to add (orientation/feedback gaps) and to delete.

## 13c. Subtraction ledger & rearrangement
| Element / screen / setting / step | Move (remove / merge / hide / default) | Evidence | Migration note |
Per-screen before → after element counts; rearranged layouts (see wireframes).

## 14. Trust & clarity
Pricing/permissions/privacy at decision points; symmetric opt-in/out; consequence-first dialogs; self-serve cancel/export/delete; automation labelled; dark patterns removed (list).

## 15. Performance feel
Loading/streaming/optimistic rules; virtualisation; offline queue; cancel/retry; engineering tickets listed separately.

## 16. Wireframes
Low-fi: entry screen, each top section, top 3–5 flows, settings, one empty & one error state. Web/mobile: HTML mock in `ux/wireframes/` or ASCII; TUI: 80×24 and 120×40 panes + legend + keymap; CLI: `--help` tree + before/after command sequences.

## 17. Before / after scorecard
Lens scores and task cost table with both columns filled; any task that got worse, justified.

## 18. Migration plan
| Phase | Ships | User-visible win | Risk / hints | Effort | Measure after |
Phase 1 = trust fixes + top-3 task placement + feedback model (cheap, visible). Flags for big restructures.

## 19. Open questions
Decisions that need product judgment or data.
