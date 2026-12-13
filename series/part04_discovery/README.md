# Part 4 — Can AI Discover an Enterprise Ontology?

Companion code for [*Can AI Discover an Enterprise Ontology?*](https://medium.com/@alitlili/can-ai-discover-an-enterprise-ontology-a267341929e2), Part 4 of *Beyond the Data Platform: Engineering the AI-Ready Enterprise*. Rule-based discovery on tables where the answer is known, scored against the approved ontology for precision and recall.

```bash
python3 -m series.part04_discovery
```

Run it from the repository's top folder. Python 3.10 or later, no packages, no network. ForgeWorks Manufacturing is fictional; every figure comes from [`data/`](../../data/).

## What the script shows

- the five shared identifier columns
- thirteen directional proposals with declared-key, containment and cardinality evidence
- precision against the ontology, 7 of 13, and recall, all six relationships (the bill of materials by both of its keys)
- why each of the five undeclared proposals is wrong, and one true reference that is out of scope

## Files

- [`run.py`](run.py) — the article's examples, in the order the article tells them
- [`expected_output.txt`](expected_output.txt) — what the script prints; `tests/test_parts.py` fails if it changes

## Built on

- `forgeworks.discovery`
- `forgeworks.governance`

The shared code lives in [`forgeworks/`](../../forgeworks/), the data in [`data/`](../../data/) and the definitions in [`models/`](../../models/). The script writes nothing, calls no model and reaches no network.
