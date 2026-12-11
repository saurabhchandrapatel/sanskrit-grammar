"""Fail when a package module lacks a page or index toctree entry."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PACKAGE_DIR = ROOT.parent / "sanskrit_grammar"
SOURCE_DIR = ROOT / "source"
INDEX = SOURCE_DIR / "index.rst"

module_pages = {
    "modules/{}".format(path.stem)
    for path in PACKAGE_DIR.glob("*.py")
    if path.stem != "__init__"
}
module_pages.add("api/package")
toctree_entries = set(
    re.findall(r"(?m)^\s+((?:modules|api)/[\w]+)\s*$", INDEX.read_text(encoding="utf-8"))
)

missing_pages = sorted(
    page for page in module_pages
    if not (SOURCE_DIR / "{}.rst".format(page)).is_file()
)
missing_entries = sorted(module_pages - toctree_entries)

if missing_pages or missing_entries:
    if missing_pages:
        print("Missing documentation pages: {}".format(", ".join(missing_pages)))
    if missing_entries:
        print("Missing index toctree entries: {}".format(", ".join(missing_entries)))
    raise SystemExit(1)

print("Documentation covers all {} public modules.".format(len(module_pages)))
