#!/usr/bin/env python3
"""screen_map.py — analyze a product's screen map for depth, click cost, and structural smells.

Usage:
  python screen_map.py ux/screen-map.json            tree + per-feature depth/step cost
  python screen_map.py ux/screen-map.json --orphans  orphans, dead ends, duplicate targets, hidden entries
  python screen_map.py ux/screen-map.json --tasks ux/tasks.json   score tasks (frequency x depth mismatch)

Input format (see assets/screen-map.example.json):
{
  "entry": "home",
  "screens": {
    "home": {"title": "Home", "controls": [
        {"label": "Projects", "to": "projects", "via": "sidebar"},
        {"label": "Settings", "to": "settings", "via": "menu"},
        {"label": "Export all", "action": "export", "via": "shortcut", "visible": false}
    ]},
    ...
  }
}
"via" is free text (sidebar, tab, button, menu, overflow, context-menu, shortcut, url, command, hover, long-press).
"visible": false marks a control with no on-screen affordance. "action" marks a terminal feature rather than a screen.
Optional per-control "steps": extra user actions needed (default 1).
"""
import json, sys
from collections import defaultdict, deque

HIDDEN_VIA = {"shortcut", "url", "command", "hover", "long-press", "right-click", "context-menu", "secret"}


def load(path):
    with open(path) as f:
        return json.load(f)


def bfs(m, visible_only=False):
    """Shortest path (in steps) from entry to every screen and every action.
    visible_only=True ignores controls with visible:false or a hidden `via`."""
    screens = m["screens"]
    dist = {m["entry"]: (0, 0, [])}  # id -> (depth, steps, path)
    feats = {}  # action -> (depth, steps, path, screen, control)
    q = deque([m["entry"]])
    while q:
        s = q.popleft()
        d, st, path = dist[s]
        for c in screens.get(s, {}).get("controls", []):
            if visible_only and ((c.get("visible", True) is False) or c.get("via") in HIDDEN_VIA):
                continue
            cost = c.get("steps", 1)
            if "to" in c:
                t = c["to"]
                if t not in dist or dist[t][1] > st + cost:
                    dist[t] = (d + 1, st + cost, path + [(s, c["label"])])
                    q.append(t)
            if "action" in c:
                a = c["action"]
                if a not in feats or feats[a][1] > st + cost:
                    feats[a] = (d, st + cost, path + [(s, c["label"])], s, c)
    return dist, feats


def tree(m):
    screens = m["screens"]
    dist, feats = bfs(m)
    seen = set()

    def walk(s, ind):
        tag = "" if s not in seen else "  (again)"
        print(f"{'  ' * ind}[{dist[s][0]}] {screens[s].get('title', s)} <{s}>{tag}")
        if s in seen:
            return
        seen.add(s)
        for c in screens[s].get("controls", []):
            hidden = (c.get("visible", True) is False) or c.get("via") in HIDDEN_VIA
            flag = " ⚠hidden" if hidden else ""
            if "to" in c and c["to"] in screens:
                print(f"{'  ' * (ind + 1)}- {c['label']} ({c.get('via', '?')}){flag} →")
                walk(c["to"], ind + 2)
            elif "to" in c:
                print(f"{'  ' * (ind + 1)}- {c['label']} → MISSING SCREEN {c['to']}")
            else:
                print(f"{'  ' * (ind + 1)}- {c['label']} ({c.get('via', '?')}){flag} ⇒ {c.get('action')}")

    walk(m["entry"], 0)
    print("\nFeature cost (depth / steps / path):")
    for a, (d, st, path, s, c) in sorted(feats.items(), key=lambda kv: (-kv[1][0], -kv[1][1])):
        p = " > ".join(l for _, l in path)
        hidden = (c.get("visible", True) is False) or c.get("via") in HIDDEN_VIA
        print(f"  depth {d}  steps {st:>2}  {a:<28} {p}{'   ⚠hidden' if hidden else ''}")
    unreachable = set(screens) - set(dist)
    if unreachable:
        print("\nUNREACHABLE screens (no path from entry):", ", ".join(sorted(unreachable)))


def orphans(m):
    screens = m["screens"]
    dist, feats = bfs(m)
    inbound = defaultdict(list)
    targets = defaultdict(list)
    for s, sc in screens.items():
        for c in sc.get("controls", []):
            if "to" in c:
                inbound[c["to"]].append((s, c))
                targets[(s, "screen:" + c["to"])].append(c["label"])
            if "action" in c:
                targets[(s, "action:" + c["action"])].append(c["label"])

    print("== Orphans (exactly one way in) ==")
    for s in screens:
        if s != m["entry"] and len(inbound[s]) == 1:
            src, c = inbound[s][0]
            print(f"  {s} ← {src}:{c['label']} ({c.get('via')})")

    print("\n== Hidden-only entries (only reachable via non-visible controls) ==")
    for s in screens:
        ins = inbound[s]
        if ins and all((c.get('visible', True) is False) or c.get('via') in HIDDEN_VIA for _, c in ins):
            print(f"  screen {s}: " + ", ".join(f"{src}:{c['label']}({c.get('via')})" for src, c in ins))
    for a, (d, st, path, s, c) in feats.items():
        if (c.get("visible", True) is False) or c.get("via") in HIDDEN_VIA:
            # check if any visible control anywhere exposes it
            vis = any(("action" in cc and cc["action"] == a and cc.get("visible", True) and cc.get("via") not in HIDDEN_VIA)
                      for sc in screens.values() for cc in sc.get("controls", []))
            if not vis:
                print(f"  action {a}: only via {c.get('via')} on {s}")

    print("\n== Dead ends (no outbound controls except back) ==")
    for s, sc in screens.items():
        outs = [c for c in sc.get("controls", []) if c.get("via") not in ("back", "esc")]
        if not outs:
            print(f"  {s} ({sc.get('title', s)})")

    print("\n== Duplicate targets on one screen (two controls, same destination) ==")
    for (s, t), labels in targets.items():
        if len(labels) > 1:
            print(f"  {s}: {labels} → {t}")

    print("\n== Deep screens (depth ≥ 3) ==")
    for s, (d, st, path) in sorted(dist.items(), key=lambda kv: -kv[1][0]):
        if d >= 3:
            print(f"  depth {d} steps {st}: {s}  via " + " > ".join(l for _, l in path))


FREQ = {"daily": 4, "weekly": 3, "monthly": 2, "once": 1}


def tasks(m, tpath):
    """tasks.json: [{"task": "...", "feature": "<action id>", "frequency": "daily", "audience": "everyone"}]
    Scores use the shortest VISIBLE path; a feature reachable only by shortcut/url/hover is scored as hidden."""
    _, feats_any = bfs(m)
    _, feats_vis = bfs(m, visible_only=True)
    rows = []
    for t in load(tpath):
        f = feats_vis.get(t["feature"])
        hidden = f is None
        if hidden:
            f = feats_any.get(t["feature"])
        if not f:
            rows.append((t["task"], t["frequency"], "?", "?", "FEATURE NOT IN MAP", 99))
            continue
        d, st, path, s, c = f
        disc = 1 if hidden else max(1, 5 - d)
        mismatch = FREQ.get(t["frequency"], 1) * (d + (3 if hidden else 0))
        rows.append((t["task"], t["frequency"], d, st,
                     " > ".join(l for _, l in path) + ("  ⚠hidden-only" if hidden else "") + f"  disc {disc}", mismatch))
    rows.sort(key=lambda r: -r[-1])
    print(f"{'mismatch':>8}  {'freq':<8}{'depth':>5}{'steps':>6}  task / visible path")
    for task, fr, d, st, p, mm in rows:
        print(f"{mm:>8}  {fr:<8}{str(d):>5}{str(st):>6}  {task}\n{'':30}{p}")
    print("\nHigher mismatch = frequent task buried deep or hidden. Fix the top of this list first.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    m = load(sys.argv[1])
    if "--orphans" in sys.argv:
        orphans(m)
    elif "--tasks" in sys.argv:
        tasks(m, sys.argv[sys.argv.index("--tasks") + 1])
    else:
        tree(m)
