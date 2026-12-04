"""Run every check of the notebook with one command. No GPU and no language model is needed.

    python notebook/tests/run_all.py             (from the top folder of the repo)
    python notebook/tests/run_all.py --strict    (for the hand-in: an unwritten text cell also counts as a failure)

Each step is one of the scripts in this folder, started the same way as by hand. A step is OK if the
script ends without an error. At the end one line says how many steps passed. Packages the scripts need:
pandas, matplotlib, scipy, scikit-learn and nbformat.
"""
import ast
import glob
import os
import subprocess
import sys
import tempfile

TESTS = os.path.join("notebook", "tests")
STRICT = "--strict" in sys.argv

# (what the step shows, the command after "python")
STEPS = [
    ("the file of the full run is complete", [os.path.join(TESTS, "check_results.py")]),
    ("the conversation loop ends every way a conversation can go", [os.path.join(TESTS, "test_loop.py")]),
    ("the counted metrics on the test run, against numbers counted by hand", [os.path.join(TESTS, "test_metrics.py")]),
    ("the counted metrics on the full run, against a second count", [os.path.join(TESTS, "test_full_run.py")]),
    ("the judge: what it sees, reading its answer, the saved file", [os.path.join(TESTS, "test_judge.py")]),
    ("the rating sheet: which conversations, and no Expert name in it", [os.path.join(TESTS, "test_rating_sheet.py")]),
    ("the agreement numbers on made-up ratings with a known answer", [os.path.join(TESTS, "test_agreement.py")]),
]


def run(command):
    """Start one script. Returns True if it ended without an error, and its last lines of output."""
    result = subprocess.run([sys.executable] + command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    lines = (result.stdout + result.stderr).strip().splitlines()
    return result.returncode == 0, lines[-6:]


def notebook_builds():
    """Join all section files into one notebook, as for the hand-in, and check the result:
    nbformat accepts the file, and every code cell is Python that parses."""
    import nbformat

    path = os.path.join(tempfile.mkdtemp(), "all_sections.ipynb")
    ok, lines = run([os.path.join("notebook", "build_notebook.py"), os.path.join("notebook", "sections"), path])
    if not ok:
        return False, lines
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    for cell in code_cells:
        ast.parse(cell.source)
    return True, [f"{len(notebook.cells)} cells, {len(code_cells)} code cells parse"]


def keyboard_only():
    """The keyboard check of the repo on every text and code file of the notebook folder and of coordination/."""
    files = []
    for pattern in ["notebook/sections/*", "notebook/tests/*.py", "notebook/notes/*.md", "notebook/*.md",
                    "notebook/*.py", "coordination/*.md"]:
        files += [path for path in sorted(glob.glob(pattern)) if path.endswith((".py", ".md"))]
    ok, lines = run([os.path.join("presentation", "tools", "keyboard_check.py")] + files)
    return ok, lines if not ok else [f"{len(files)} files"]


def text_cells_left():
    """How many text cells are still to write. Only with --strict this counts as a failure,
    because until the hand-in it is a to-do list for us and not a mistake in the code."""
    ok, lines = run([os.path.join(TESTS, "check_text_cells.py")])
    return (ok or not STRICT), lines[-1:]


failed = 0
for label, command in STEPS:
    ok, lines = run(command)
    print("OK  " if ok else "FAIL", label)
    if not ok:
        failed += 1
        print("\n".join("       " + line for line in lines))

for label, check in [("all sections build into one notebook that is valid", notebook_builds),
                     ("only keyboard characters in our files", keyboard_only),
                     ("text cells that are still to write" + (" (must be none)" if STRICT else " (a to-do list, not a failure)"),
                      text_cells_left)]:
    ok, lines = check()
    print("OK  " if ok else "FAIL", label + ":", lines[-1] if ok else "")
    if not ok:
        failed += 1
        print("\n".join("       " + line for line in lines))

total = len(STEPS) + 3
print()
print(f"{total - failed} of {total} steps passed")
sys.exit(1 if failed else 0)
