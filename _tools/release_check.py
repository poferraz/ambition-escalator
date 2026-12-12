#!/usr/bin/env python3
"""Verify public release hygiene, SKILL.md frontmatter, ICM token budgets, links, and SVG WCAG AA contrast.

Run from the repository root:
    python3 -I _tools/release_check.py [--strict-public]
"""
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SKIP_DIRS = {".git", "__pycache__"}
FORBIDDEN = [
    ("local macOS path", re.compile(r"/Users/")),
    ("local Linux path", re.compile(r"/home/[a-zA-Z0-9_.-]+/")),
    ("tracking token", re.compile(r"QzdS4ENs")),
    ("local file URI link", re.compile(r"file:///[^\s)`\"'<>]+")),
]

LIGHT_PAIRS = [
    ("banner-light.svg", "#FAFAFA", "#121212"),
    ("banner-light.svg", "#FAFAFA", "#525252"),
    ("banner-light.svg", "#FAFAFA", "#C81E1E"),
    ("social-preview.svg", "#FAFAFA", "#121212"),
    ("social-preview.svg", "#FAFAFA", "#525252"),
    ("social-preview.svg", "#FAFAFA", "#C81E1E"),
]

DARK_PAIRS = [
    ("banner-dark.svg", "#101216", "#F3F4F6"),
    ("banner-dark.svg", "#101216", "#9CA3AF"),
    ("banner-dark.svg", "#101216", "#F87171"),
]


def tokens(path: Path) -> int:
    return len(path.read_text(encoding="utf-8").encode("utf-8")) // 4


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    data = {}
    for line in text[3:end].splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip("\"'")
    return data


def rel_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(bg: str, fg: str) -> float:
    l1, l2 = rel_luminance(bg), rel_luminance(fg)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def main() -> None:
    strict_public = "--strict-public" in sys.argv[1:]
    root = Path(__file__).resolve().parent.parent
    failures: list[str] = []

    # 1. Links check
    links_res = subprocess.run(
        [sys.executable, "-I", str(root / "_tools" / "links.py"), str(root)],
        capture_output=True,
        text=True,
    )
    print(f"[links.py] exit={links_res.returncode} :: {links_res.stdout.strip().splitlines()[-1] if links_res.stdout.strip() else ''}")
    if links_res.returncode != 0:
        failures.append(f"links.py failed:\n{links_res.stdout}\n{links_res.stderr}")

    # 2. SKILL.md frontmatter
    fm = parse_frontmatter(root / "SKILL.md")
    if fm.get("name") != "ambition-escalator":
        failures.append(f"SKILL.md name must be 'ambition-escalator', got {fm.get('name')!r}")
    if not fm.get("description"):
        failures.append("SKILL.md description is missing")
    if fm.get("license") != "MIT":
        failures.append(f"SKILL.md license must be 'MIT', got {fm.get('license')!r}")
    print(f"[frontmatter] name={fm.get('name')} license={fm.get('license')} desc_len={len(fm.get('description', ''))}")

    # 3. Token budgets
    skill_tok = tokens(root / "SKILL.md")
    print(f"[tokens] SKILL.md: {skill_tok}")
    for ref in sorted((root / "references").glob("*.md")):
        pair_tok = skill_tok + tokens(ref)
        print(f"[tokens] SKILL.md + references/{ref.name}: {pair_tok}")
        if pair_tok >= 2500:
            failures.append(f"SKILL.md + references/{ref.name} is {pair_tok} tokens (limit < 2500)")

    concepts = [c for c in sorted((root / "concepts").glob("*.md")) if c.name not in {"CONTEXT.md", "_index.md"}]
    plan_bundle = tokens(root / "plans" / "ambition-escalator-skill.md") + sum(tokens(c) for c in concepts)
    print(f"[tokens] plan + {len(concepts)} concepts: {plan_bundle}")
    if plan_bundle >= 8000:
        failures.append(f"plan + concepts is {plan_bundle} tokens (limit < 8000)")

    # 4. Copyright & hygiene check
    raw_dir = root / "sources" / "raw"
    if strict_public and raw_dir.exists():
        extra_raw = [p.name for p in sorted(raw_dir.iterdir()) if p.name != "README.md"]
        if extra_raw:
            failures.append(f"strict-public: unexpected files in sources/raw/: {extra_raw}")

    scanned = 0
    for f in sorted(root.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(root).as_posix()
        if SKIP_DIRS & set(f.relative_to(root).parts):
            continue
        if rel == "_tools/release_check.py":
            continue
        if f.suffix.lower() not in {".md", ".txt", ".py", ".yml", ".yaml", ".svg"}:
            continue
        scanned += 1
        text = f.read_text(encoding="utf-8", errors="replace")
        for label, pat in FORBIDDEN:
            if pat.search(text):
                failures.append(f"hygiene ({label}) matched in {rel}")
    print(f"[hygiene] scanned={scanned} files strict_public={strict_public}")

    # 5. SVG palette presence & WCAG AA contrast
    for filename, bg, fg in LIGHT_PAIRS + DARK_PAIRS:
        svg_path = root / "assets" / filename
        if not svg_path.is_file():
            failures.append(f"missing SVG asset: assets/{filename}")
            continue
        svg_text = svg_path.read_text(encoding="utf-8")
        if bg.lower() not in svg_text.lower() or fg.lower() not in svg_text.lower():
            failures.append(f"assets/{filename} missing expected palette color {bg} or {fg}")
        ratio = contrast_ratio(bg, fg)
        print(f"[contrast] {filename}: {fg} on {bg} = {ratio:.2f}:1")
        if ratio < 4.5:
            failures.append(f"contrast failure in {filename}: {fg} on {bg} is {ratio:.2f}:1 (< 4.5:1)")

    if failures:
        print("\nFAILED:")
        for item in failures:
            print(f" - {item}")
        sys.exit(1)

    print("\nok: all release checks passed")


if __name__ == "__main__":
    main()
