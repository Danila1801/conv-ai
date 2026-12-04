"""Stop while a text cell is still to be written.

The text cells of the notebook are written by us. Until a cell is written, its place holds a marked line:

    [Dan writes this text cell: ...]      in 03_data.py
    _Text to write (Dan): ..._            in 02_setup.py, 04_methodology.py and 05_run.py

This script lists the marked lines that are left. If there is one, it ends with an error.
Run it before the notebook for the hand-in is built, from the top folder of the repo:

    python notebook/tests/check_text_cells.py                         (all files in notebook/sections)
    python notebook/tests/check_text_cells.py notebook/final.ipynb    (a built notebook)
"""
import json
import os
import sys

# a line with one of these in it is a text cell that nobody has written yet
MARKS = ["Text to write (", "writes this text cell"]


def lines_of(path):
    """The lines of a section file, or the lines of all cells of a built notebook."""
    with open(path, encoding="utf-8") as f:
        if not path.endswith(".ipynb"):
            return f.read().splitlines()
        lines = []
        for cell in json.load(f)["cells"]:
            lines += "".join(cell["source"]).splitlines()
        return lines


def find_marked_lines(paths):
    found = []
    for path in paths:
        for number, line in enumerate(lines_of(path), start=1):
            if any(mark in line for mark in MARKS):
                found.append((path, number, line.strip()))
    return found


if __name__ == "__main__":
    paths = sys.argv[1:]
    if not paths:
        folder = os.path.join("notebook", "sections")
        paths = [os.path.join(folder, name) for name in sorted(os.listdir(folder)) if name.endswith((".md", ".py"))]
    found = find_marked_lines(paths)
    for path, number, line in found:
        print(f"{path}, line {number}: {line}")
    if found:
        sys.exit(f"{len(found)} text cells are still to write")
    print("no marked line left in", len(paths), "files")
