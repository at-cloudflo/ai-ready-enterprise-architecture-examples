# Part 3 — Ontology Is Not a Graph Database

Companion code for [*Ontology Is Not a Graph Database*](https://medium.com/@alitlili/ontology-is-not-a-graph-database-60748186d8e9), Part 3 of *Beyond the Data Platform: Engineering the AI-Ready Enterprise*. The ontology as a validated catalog, its boundary with the semantic model, two implementations of one path, and how a changed rule shows up as drift.

```bash
python3 -m series.part03_ontology
```

Run it from the repository's top folder. Python 3.10 or later, no packages, no network. ForgeWorks Manufacturing is fictional; every figure comes from [`data/`](../../data/).

## What the script shows

- seven types with their keys; six approved relationships with cardinality, impact direction and mapping
- mapping validation against the schema, and what it refuses
- the semantic model refusing a component dimension
- the same dependency answered by a hand-written join and by an edge walk generated from the model
- a changed direction-of-impact rule: the walk follows it, the hand-written join does not, and the two disagree

## Files

- [`run.py`](run.py) — the article's examples, in the order the article tells them
- [`expected_output.txt`](expected_output.txt) — what the script prints; `tests/test_parts.py` fails if it changes

## Built on

- `forgeworks.governance`
- `forgeworks.projection`
- `forgeworks.graph`
- `models/ontology.json`

The shared code lives in [`forgeworks/`](../../forgeworks/), the data in [`data/`](../../data/) and the definitions in [`models/`](../../models/). The script writes nothing, calls no model and reaches no network.
