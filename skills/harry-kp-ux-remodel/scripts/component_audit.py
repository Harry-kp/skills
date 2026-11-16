#!/usr/bin/env python3
"""component_audit.py — find duplicate components, token violations and motion inconsistencies in a UI codebase.

Usage:
  python component_audit.py <src-dir> [--tokens tokens.json] [--kit components/ui] [--top 30]

Heuristic, language-agnostic (regex), works on: .tsx .jsx .ts .js .vue .svelte .css .scss .less .html, and
.py (Textual/Rich/urwid), .rs (ratatui), .go (bubbletea) for component-name checks.

Reports:
  1. Suspicious sibling component names (Button/Btn/PrimaryButton/ButtonNew, Modal/Dialog, Select/Dropdown…)
  2. Near-duplicate files (normalised markup hash) — likely copy-paste
  3. Hard-coded design values bypassing tokens: colours, px sizes, radii, shadows, z-index, durations
  4. Inline styles and one-off class soup per file
  5. Components defined inside pages/screens/routes instead of the kit
  6. Raw primitives used where a kit component exists (<button> when Button exists, etc.)
  7. Motion vocabulary: distinct durations/easings in use

Everything here is a lead, not a verdict. Read the hits.
"""
import hashlib, json, os, re, sys
from collections import Counter, defaultdict

UI_EXT = {".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte", ".html", ".css", ".scss", ".less", ".sass", ".styl"}
CODE_EXT = UI_EXT | {".py", ".rs", ".go"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", "out", "coverage", "vendor", "target",
             "__pycache__", ".venv", "venv", "storybook-static", ".svelte-kit"}

# component definition patterns
DEF_PATTERNS = [
    re.compile(r"(?:export\s+)?(?:default\s+)?function\s+([A-Z][A-Za-z0-9]*)\s*\("),
    re.compile(r"(?:export\s+)?const\s+([A-Z][A-Za-z0-9]*)\s*(?::[^=]+)?=\s*(?:React\.)?(?:memo|forwardRef)?\(?\s*(?:\([^)]*\)|[a-zA-Z_]+)\s*=>"),
    re.compile(r"(?:export\s+)?const\s+([A-Z][A-Za-z0-9]*)\s*=\s*styled[\.(]"),
    re.compile(r"class\s+([A-Z][A-Za-z0-9]*)\s*(?:\([^)]*\))?\s*(?:extends|:)"),  # js/py classes
    re.compile(r"(?:pub\s+)?struct\s+([A-Z][A-Za-z0-9]*)"),                         # rust
    re.compile(r"type\s+([A-Z][A-Za-z0-9]*)\s+struct"),                               # go
]
SVELTE_VUE_NAME = re.compile(r"([A-Z][A-Za-z0-9]*)\.(?:vue|svelte)$")

# families of names that usually mean "the same component, implemented twice"
FAMILIES = {
    "button": ["button", "btn", "cta", "actionbutton", "iconbutton", "linkbutton"],
    "modal": ["modal", "dialog", "popup", "overlay", "lightbox"],
    "select": ["select", "dropdown", "picker", "combobox", "listbox"],
    "toggle": ["toggle", "switch", "checkbox"],
    "input": ["input", "textfield", "textbox", "field", "textinput"],
    "toast": ["toast", "snackbar", "notification", "alert", "banner", "flash"],
    "tabs": ["tabs", "tab", "tabbar", "segmented"],
    "card": ["card", "tile", "panel", "box"],
    "table": ["table", "grid", "datagrid", "datatable"],
    "list": ["list", "listview", "listitem", "row"],
    "menu": ["menu", "contextmenu", "popover", "flyout"],
    "tooltip": ["tooltip", "hint", "hovercard"],
    "spinner": ["spinner", "loader", "loading", "skeleton", "progress"],
    "avatar": ["avatar", "userpic", "profileimage"],
    "badge": ["badge", "tag", "chip", "pill", "label"],
    "sheet": ["sheet", "drawer", "sidepanel", "slideover"],
    "empty": ["empty", "emptystate", "placeholder", "nodata"],
}
SUFFIX_NOISE = re.compile(r"(new|old|v2|v3|2|3|legacy|copy|temp|tmp|final|wrapper|container|base|simple|custom)$", re.I)

HEX = re.compile(r"(?<![\w-])#(?:[0-9a-fA-F]{3}){1,2}\b")
RGB = re.compile(r"\b(?:rgba?|hsla?)\([^)]*\)")
PX = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)px\b")
ZIDX = re.compile(r"z-index\s*:\s*(\d+)")
SHADOW = re.compile(r"box-shadow\s*:\s*([^;}]+)")
RADIUS = re.compile(r"border-radius\s*:\s*([^;}]+)")
DURATION = re.compile(r"(\d*\.?\d+)(ms|s)\b")
EASING = re.compile(r"\b(ease-in-out|ease-in|ease-out|ease|linear|cubic-bezier\([^)]*\)|steps\([^)]*\)|spring)\b")
MOTION_CTX = re.compile(r"(transition|animation|duration|easing|ease|keyframes|framer|motion|spring|animate)", re.I)
INLINE_STYLE = re.compile(r"style\s*=\s*\{\{|style\s*=\s*\"[^\"]{10,}\"|:style\s*=")
TAILWIND_ARBITRARY = re.compile(r"\[(?:#|\d+px|\d+rem)[^\]]*\]")
RAW_PRIMITIVE = re.compile(r"<(button|input|select|textarea|dialog|a|table)\b")
PAGE_DIR = re.compile(r"(^|/)(pages|screens|routes|views|app)(/|$)")
KIT_DIR_DEFAULT = re.compile(r"(^|/)(components/ui|ui|design-system|kit|primitives|shared/components)(/|$)")


def walk(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            p = os.path.join(dp, f)
            if os.path.splitext(f)[1] in CODE_EXT:
                yield p


def read(p):
    try:
        with open(p, encoding="utf-8", errors="ignore") as fh:
            return fh.read()
    except Exception:
        return ""


def norm_markup(src):
    """Strip identifiers/text; keep tag structure + attribute names for similarity hashing."""
    s = re.sub(r"//.*|/\*.*?\*/|<!--.*?-->", "", src, flags=re.S)
    tags = re.findall(r"<([A-Za-z][\w.-]*)((?:\s+[\w:@.-]+)*)", s)
    seq = ["<" + t + "".join(sorted(set(a.split()))) for t, a in tags]
    return seq


def family_of(name):
    n = SUFFIX_NOISE.sub("", name.lower())
    for fam, words in FAMILIES.items():
        for w in words:
            if n == w or n.endswith(w) or n.startswith(w):
                return fam
    return None


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    root = sys.argv[1].rstrip("/")
    top = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 30
    kit_re = re.compile(re.escape(sys.argv[sys.argv.index("--kit") + 1])) if "--kit" in sys.argv else KIT_DIR_DEFAULT
    tokens = set()
    if "--tokens" in sys.argv:
        try:
            tj = json.load(open(sys.argv[sys.argv.index("--tokens") + 1]))
            def flat(o):
                if isinstance(o, dict):
                    for v in o.values(): yield from flat(o[v] if False else v)
                elif isinstance(o, list):
                    for v in o: yield from flat(v)
                else:
                    yield str(o).lower()
            tokens = set(flat(tj))
        except Exception as e:
            print(f"[warn] could not read tokens: {e}")

    files = list(walk(root))
    print(f"Scanned {len(files)} files under {root}\n")

    defs = defaultdict(list)          # name -> [paths]
    fam_members = defaultdict(set)    # family -> {names}
    hashes = defaultdict(list)        # hash -> [paths]
    hard = Counter(); hard_by_file = Counter()
    inline_by_file = Counter(); arb_by_file = Counter()
    page_defs = []                    # (name, path)
    raw_prims = Counter()             # (tag, file)
    durations = Counter(); easings = Counter()
    kit_names = set()

    for p in files:
        rel = os.path.relpath(p, root)
        src = read(p)
        ext = os.path.splitext(p)[1]

        names = set()
        m = SVELTE_VUE_NAME.search(rel)
        if m: names.add(m.group(1))
        for pat in DEF_PATTERNS:
            names.update(pat.findall(src))
        for n in names:
            if len(n) < 3: continue
            defs[n].append(rel)
            f = family_of(n)
            if f: fam_members[f].add(n)
            if kit_re.search(rel): kit_names.add(n)
            if PAGE_DIR.search(rel) and not kit_re.search(rel) and f:
                page_defs.append((n, rel))

        if ext in UI_EXT:
            seq = norm_markup(src)
            if len(seq) >= 8:
                hashes[hashlib.md5(" ".join(seq).encode()).hexdigest()].append(rel)
            vals = [v.lower() for v in HEX.findall(src)] + [v.lower() for v in RGB.findall(src)]
            vals = [v for v in vals if v not in tokens]
            for v in vals: hard[("colour", v)] += 1
            for v in PX.findall(src):
                if float(v) not in (0, 1): hard[("px", v + "px")] += 1
            for v in ZIDX.findall(src): hard[("z-index", v)] += 1
            for v in SHADOW.findall(src): hard[("shadow", v.strip()[:40])] += 1
            for v in RADIUS.findall(src): hard[("radius", v.strip()[:20])] += 1
            hard_by_file[rel] += len(vals) + len(PX.findall(src))
            inline_by_file[rel] += len(INLINE_STYLE.findall(src))
            arb_by_file[rel] += len(TAILWIND_ARBITRARY.findall(src))
            for line in src.splitlines():
                if MOTION_CTX.search(line):
                    for d, u in DURATION.findall(line): durations[d + u] += 1
                    for e in EASING.findall(line): easings[e] += 1
            if ext in {".tsx", ".jsx", ".vue", ".svelte", ".html"}:
                for t in RAW_PRIMITIVE.findall(src): raw_prims[(t, rel)] += 1

    # 1. sibling names
    print("== 1. Suspicious sibling components (same family, different names) ==")
    for fam, names in sorted(fam_members.items()):
        if len(names) > 1:
            print(f"  {fam:<8} " + ", ".join(f"{n} ({len(defs[n])})" for n in sorted(names)))
            for n in sorted(names):
                for path in defs[n][:3]: print(f"{'':12}{n:<24} {path}")
    multi = {n: ps for n, ps in defs.items() if len(ps) > 1 and family_of(n)}
    if multi:
        print("  Same name defined in several files:")
        for n, ps in sorted(multi.items()):
            print(f"    {n}: " + ", ".join(ps[:4]))

    # 2. near-duplicates
    print("\n== 2. Near-duplicate files (identical normalised markup structure) ==")
    dup = [ps for ps in hashes.values() if len(ps) > 1]
    for ps in sorted(dup, key=len, reverse=True)[:top]:
        print("  " + "  ~  ".join(ps))
    if not dup: print("  none")

    # 3. hard-coded values
    print(f"\n== 3. Hard-coded design values (top {top}; values appearing in tokens were excluded) ==")
    for (kind, v), c in hard.most_common(top):
        print(f"  {c:>4}  {kind:<8} {v}")
    print("  Files with most hard-coded values:")
    for f, c in hard_by_file.most_common(10): print(f"  {c:>4}  {f}")
    print(f"  Distinct colours: {len([k for k in hard if k[0]=='colour'])}   distinct px sizes: {len([k for k in hard if k[0]=='px'])}   "
          f"distinct z-indexes: {len([k for k in hard if k[0]=='z-index'])}   distinct shadows: {len([k for k in hard if k[0]=='shadow'])}   distinct radii: {len([k for k in hard if k[0]=='radius'])}")

    # 4. inline styles / arbitrary classes
    print("\n== 4. Inline styles and arbitrary utility values per file (top 10) ==")
    for f, c in inline_by_file.most_common(10):
        if c: print(f"  inline {c:>3}  {f}")
    for f, c in arb_by_file.most_common(10):
        if c: print(f"  arbitrary {c:>3}  {f}")

    # 5. components in pages
    print("\n== 5. UI-family components defined inside pages/screens/routes (should live in the kit) ==")
    for n, p in sorted(page_defs)[:top]: print(f"  {n:<24} {p}")
    if not page_defs: print("  none")

    # 6. raw primitives where kit has an equivalent
    print("\n== 6. Raw primitives used where a kit component exists ==")
    kit_fams = {family_of(n) for n in kit_names if family_of(n)}
    prim_fam = {"button": "button", "input": "input", "select": "select", "textarea": "input", "dialog": "modal", "table": "table", "a": None}
    agg = Counter()
    for (t, f), c in raw_prims.items():
        fam = prim_fam.get(t)
        if fam and fam in kit_fams and not kit_re.search(f): agg[(t, f)] += c
    for (t, f), c in agg.most_common(top): print(f"  <{t}> ×{c:<3} {f}")
    if not agg: print("  none detected (or no kit dir found — pass --kit <dir>)")
    if kit_names: print(f"  kit components seen: {len(kit_names)} e.g. " + ", ".join(sorted(kit_names)[:12]))

    # 7. motion vocabulary
    print("\n== 7. Motion vocabulary ==")
    print(f"  distinct durations: {len(durations)}  " + ", ".join(f"{d}×{c}" for d, c in durations.most_common(12)))
    print(f"  distinct easings:   {len(easings)}  " + ", ".join(f"{e}×{c}" for e, c in easings.most_common(8)))
    if len(durations) > 6: print("  → more than ~5 durations in use: define motion tokens (fast/base/slow)")

    print("\nNext: open the top hits, decide a keeper per family, list call sites to migrate, and record findings (lens 13/14).")


if __name__ == "__main__":
    main()
