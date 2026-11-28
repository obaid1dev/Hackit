#!/usr/bin/env python3
"""Compute weighted hackathon idea scores.

Usage:
    python score_ideas.py ideas.json

ideas.json is a list of objects. Scores are 1-5. Example:
[
  {"name": "Idea A", "demo": 5, "feasibility": 4, "fit": 4, "gap": 4,
   "problem": 4, "tech": 3, "sponsor": 3}
]
"""
import json
import sys

WEIGHTS = {
    "demo": 25,
    "feasibility": 20,
    "fit": 15,
    "gap": 15,
    "problem": 10,
    "tech": 10,
    "sponsor": 5,
}


def score(idea):
    total = 0.0
    for key, weight in WEIGHTS.items():
        value = idea.get(key)
        if not isinstance(value, (int, float)) or not 1 <= value <= 5:
            raise ValueError(f"{idea.get('name', '?')}: '{key}' must be a number from 1 to 5")
        total += value / 5 * weight
    return round(total, 1)


def verdict(total):
    if total >= 80:
        return "strong"
    if total >= 65:
        return "viable, tight scope"
    return "pass"


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1]) as f:
        ideas = json.load(f)
    rows = [(score(i), i.get("name", "?")) for i in ideas]
    rows.sort(reverse=True)
    print(f"{'Score':>6}  {'Verdict':<20} Idea")
    for total, name in rows:
        print(f"{total:>6}  {verdict(total):<20} {name}")


if __name__ == "__main__":
    main()
