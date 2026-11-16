# Lens 4 — Feedback & system status

**Good looks like:** the user never wonders "did that work?", "is it still going?", "is this current?", or "what just changed?". Every action answers immediately; every background process is visible from wherever the user is; every piece of data says how fresh it is when freshness matters.

## Checks

**Action acknowledgement (within ~100 ms, resolved within ~1 s)**
- Click/keypress → immediate visible response (pressed state, spinner on the button, optimistic row insert, cursor moves, TUI status line changes).
- Completion → visible, specific confirmation at the point of action (toast with outcome, list updates, "Saved 14:02" indicator). Not a silent return to the previous screen.
- Failure → visible, specific, with a next step (lens 5).

**In-progress feedback**
- <1 s: nothing needed beyond pressed state. 1–10 s: spinner/skeleton with context ("Importing 240 rows…"). >10 s: progress with amount done, ETA or step names, and cancel.
- Long jobs run in the background; the user can keep working; a status strip/tray shows them; completion notifies.
- Buttons disable (and say why/what's happening) during submission to prevent double-submits.

**Global status**
- Connection/sync/auth state visible when it's abnormal (offline, syncing, token expiring) from every screen, not only on a dedicated page.
- Background job queue visible (count + tap-to-see).
- TUI: mode, current file/context, counts, and last action result on the status line.

**Data freshness and staleness**
- Lists refresh after their own mutations; cross-screen effects (count badges, dashboards) update too.
- Live data shows "updated 10 s ago" / auto-refresh indicator; stale data after reconnect is refreshed or flagged.
- Editing something another session changed warns before overwrite.

**Location and selection feedback**
- Current nav item highlighted; breadcrumb/title; selected rows visibly selected with a count; active filters visible as chips with a clear-all.

**Notifications**
- Each notification says what happened, where, and links to it; grouped when many; dismissable; a place to see history.
- No notification for things the user just did themselves on the same screen.

**Undo surfaces as feedback**
- "Deleted 'X'. Undo" is the best confirmation for reversible actions.

**Mode and state changes**
- Entering edit mode, selection mode, insert mode, admin mode: the UI shows it (header changes, legend changes, border colour).

## Detection
- Walk each action in the inventory with a stopwatch: note time to first response, time to resolution, what visibly changed, where.
- Perform cross-screen mutations and check every surface that should reflect them.
- Simulate offline / slow network; check that status appears without the user navigating.
- Grep code for mutations with no UI consequence (e.g. API call followed only by `console.log`).

## Fix directions
- Define the feedback model: pressed state everywhere; optimistic update for low-risk local mutations; skeletons for loads; progress + cancel for long jobs; status strip for background/global state; toast with undo for reversible actions; inline confirmation for saves.
- One toast system, one position, one duration rule; errors persist until dismissed, successes auto-dismiss.
