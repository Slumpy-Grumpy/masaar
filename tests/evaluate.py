"""Measure how often MASAAR is right on a labelled set of messages.

Usage (from the project folder):
    python -m tests.evaluate            # rules only (free, no API key needed)
    python -m tests.evaluate --ai       # also the AI, using OPENAI_API_KEY (costs a little)

A "scam" message counts as caught when the result is medium or high.
A "safe" message counts as a false alarm when the result is medium or high.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

from backend.analysis import demo_check  # noqa: E402

FLAGGED = {"medium", "high"}


def load():
    with open(os.path.join(HERE, "eval_messages.json"), encoding="utf-8") as f:
        return json.load(f)


def score(results):
    tp = sum(1 for m, lvl in results if m["label"] == "scam" and lvl in FLAGGED)
    fn = [m for m, lvl in results if m["label"] == "scam" and lvl not in FLAGGED]
    fp = [(m, lvl) for m, lvl in results if m["label"] == "safe" and lvl in FLAGGED]
    tn = sum(1 for m, lvl in results if m["label"] == "safe" and lvl not in FLAGGED)
    scams, safes = tp + len(fn), tn + len(fp)
    return {
        "scams_caught": f"{tp}/{scams} ({100 * tp // max(scams, 1)}%)",
        "false_negatives": [m["id"] for m in fn],
        "safe_correct": f"{tn}/{safes} ({100 * tn // max(safes, 1)}%)",
        "false_positives": [f'{m["id"]} ({lvl})' for m, lvl in fp],
    }


def run_rules(messages):
    return [(m, demo_check(m["text"], m["lang"])["risk_level"]) for m in messages]


def run_ai(messages):
    from fastapi.testclient import TestClient
    from backend import main
    client = TestClient(main.app)
    main.limiter.max_requests = 10_000
    out = []
    for m in messages:
        r = client.post("/api/analyze", data={"message": m["text"], "language": m["lang"]})
        body = r.json()
        if body.get("engine") != "ai":
            raise SystemExit("AI is not answering (no key, no credit, or an error). Rules-only results above still apply.")
        out.append((m, body["risk_level"]))
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ai", action="store_true", help="also evaluate the AI engine")
    args = parser.parse_args()
    messages = load()
    print("Rules (demo mode):", json.dumps(score(run_rules(messages)), indent=2, ensure_ascii=False))
    if args.ai:
        print("AI:", json.dumps(score(run_ai(messages)), indent=2, ensure_ascii=False))
