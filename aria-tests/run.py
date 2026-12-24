#!/usr/bin/env python3
"""Usage:
  python3 run.py prompt            print the cases, without answers, to give to the model
  python3 run.py score FILE.json   score a reply saved as {"T001": "pass", ...}
"""
import json, sys, pathlib

CASES = json.loads((pathlib.Path(__file__).parent / "cases.json").read_text())
VERDICTS = {"error", "warning", "pass"}

def prompt():
    print("Using the aria-in-html skill, judge each HTML snippet. Reply with only a JSON object "
          'mapping id to "error", "warning" or "pass". Give the most severe level that applies. '
          "Judge ARIA in HTML conformance only.\n")
    for c in CASES:
        print(f'{c["id"]}: {c["html"]}')

def score(path):
    got = json.loads(pathlib.Path(path).read_text())
    fails = [c for c in CASES if got.get(c["id"]) not in c.get("accept", [c["expected"]])]
    for c in fails:
        print(f'{c["id"]} expected {c["expected"]}, got {got.get(c["id"], "nothing")}: {c["rule"]}\n    {c["html"]}')
    missed = sum(c["expected"] != "pass" and got.get(c["id"]) == "pass" for c in fails)
    false = sum(c["expected"] == "pass" and got.get(c["id"]) in VERDICTS for c in fails)
    print(f"\n{len(CASES) - len(fails)}/{len(CASES)} passed. Missed problems: {missed}. False positives: {false}.")
    sys.exit(1 if fails else 0)

if len(sys.argv) == 2 and sys.argv[1] == "prompt":
    prompt()
elif len(sys.argv) == 3 and sys.argv[1] == "score":
    score(sys.argv[2])
else:
    sys.exit(__doc__)
