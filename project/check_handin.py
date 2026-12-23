"""Looks at your project before you hand it in. Run it in a cell of a notebook in the same folder: !python check_handin.py
It needs nothing but Python. The site checks more than this, but these are the faults that happen most often."""

import json
from pathlib import Path

FILES = ["model.ipynb", "plan.md", "report.md", "scores.csv", "slices.csv", "test_predictions.csv", "results.json"]
notes = []
total = 0

for name in FILES:
    path = Path(name)
    if not path.is_file():
        notes.append(f"{name} is missing in this folder")
        continue
    size = path.stat().st_size
    total += len(path.read_text(encoding="utf-8"))
    print(f"{name:22} {size:>8,} bytes")
    if size > 200_000:
        notes.append(f"{name} is larger than 200,000 bytes: fewer or smaller charts, or a smaller test set")
print(f"{'together':22} {total:>8,} characters. The limit is 300,000.")
if total > 295_000:
    notes.append("all files together are too large: fewer or smaller charts, or a smaller test set")

if Path("model.ipynb").is_file():
    cells = json.loads(Path("model.ipynb").read_text(encoding="utf-8"))["cells"]
    code = [cell for cell in cells if cell["cell_type"] == "code" and "".join(cell["source"]).strip()]
    if [cell["execution_count"] for cell in code] != list(range(1, len(code) + 1)):
        notes.append("the cells were not run from top to bottom: choose Restart Kernel and Run All Cells, wait, and save")
    if any(output["output_type"] == "error" for cell in code for output in cell["outputs"]):
        notes.append("a cell of the notebook shows an error")

if Path("results.json").is_file():
    results = json.loads(Path("results.json").read_text(encoding="utf-8"))
    empty = [name for name, value in results.items() if value is None]
    if empty:
        notes.append("results.json has no value for " + ", ".join(empty))
    known = {"casual", "registered", "cnt", "income"} & set(results.get("features") or [])
    if known:
        notes.append("these features know the answer: " + ", ".join(sorted(known)))

if Path("report.md").is_file():
    lines = Path("report.md").read_text(encoding="utf-8").splitlines()
    count = len(" ".join(line for line in lines if not line.startswith("|")).split())
    print(f"report.md has about {count} words. It should have 800 to 1,200.")
    if not 800 <= count <= 1200:
        notes.append("the length of the report")

print("\n".join("- " + note for note in notes) if notes else "Nothing found. Now read your report once more, aloud.")
