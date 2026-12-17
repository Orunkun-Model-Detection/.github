"""Validate community documentation without third-party dependencies."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []
files = [p for p in root.rglob("*.md") if ".git" not in p.parts]
for path in files:
    content = path.read_text(encoding="utf-8")
    if re.search(r"RSNA|DICOM|macro.?AUC|rsna-", content, re.I):
        errors.append(f"{path.relative_to(root)}: obsolete project reference")
    if content.count("```") % 2:
        errors.append(f"{path.relative_to(root)}: unmatched code fence")
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
        if re.match(r"https?://", target):
            continue
        if not (path.parent / target.split("#")[0]).exists():
            errors.append(f"{path.relative_to(root)}: broken link {target}")
if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f"Checked {len(files)} English PetFinder community documents.")
