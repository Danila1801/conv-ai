"""Run the notebook's section files as plain Python, in one shared namespace, like cells of one notebook.

    from load_sections import load
    nb = load(["02_setup.py", "03_data.py", "04_methodology.py"])
    nb["run_conversation"](...)

Run from the top folder of the repo: 03_data.py looks for the data in data/ and for results/dialogue_ids.json.
"""
import os

SECTIONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sections")


def load(names, namespace=None):
    namespace = {} if namespace is None else namespace
    for name in names:
        path = os.path.join(SECTIONS, name)
        with open(path, encoding="utf-8") as f:
            exec(compile(f.read(), path, "exec"), namespace)
    return namespace
