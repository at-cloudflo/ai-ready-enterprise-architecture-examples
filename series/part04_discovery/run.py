from forgeworks.discovery import candidates, evidence
from forgeworks.governance import validate_ontology

from series._common import fixtures, note, section, table, title

WHY_WRONG = {
    "order_lines.order_id -> shipments.order_id":
        "siblings: both refer to orders; accepting this approves Part 2's fan-out join",
    "orders.order_id -> shipments.order_id":
        "one shipment per order in the sample; an order can ship in parts",
    "suppliers.supplier_id -> components.supplier_id":
        "each supplier happens to supply one part; a supplier supplies many",
    "bom.component_id -> inventory.component_id":
        "inventory is a stock snapshot, not the component master",
    "components.component_id -> inventory.component_id":
        "same: one row per component makes the snapshot look like the master",
}


def approved_relationship(reference: str, model: dict) -> int | None:
    """Index of the approved relationship a proposed reference expresses, if any."""
    child, parent = (side.strip().split(".") for side in reference.split("->"))
    key_tables = {cls: key.split(".")[0] for cls, key in model["keys"].items()}
    for index, relationship in enumerate(model["relationships"]):
        table_name, _, columns = relationship["source"].partition(".")
        ends = {key_tables[relationship["from"]], key_tables[relationship["to"]]}
        if child[0] == table_name and child[1] in columns.split("+") and parent[0] in ends - {table_name}:
            return index
    return None


def in_approved_model(reference: str, model: dict) -> bool:
    return approved_relationship(reference, model) is not None


def main() -> None:
    title(4, "Can AI Discover an Enterprise Ontology?")
    model = validate_ontology()
    with fixtures() as con:
        section("Step one: identifier columns shared by more than one table")
        table(["column", "found in", "status"],
              [(c["candidate_key"], ", ".join(c["observed_in"]), c["status"]) for c in candidates(con)])

        section("Step two: directional proposals with profiling evidence")
        proposals = evidence(con)
        table(["proposed reference", "declared FK", "containment", "max rows/key", "in approved model"],
              [(p["proposed_reference"], p["declared_foreign_key"], p["containment"], p["max_rows_per_key"],
                in_approved_model(p["proposed_reference"], model)) for p in proposals])
        real = [p for p in proposals if p["declared_foreign_key"]]
        approved = [p for p in proposals if in_approved_model(p["proposed_reference"], model)]
        note(f"{len(proposals)} proposals; {len(real)} backed by a declared key; {len(approved)} in the ontology.")
        note(f"Containment is {sorted({p['containment'] for p in proposals})} for every one of them.")
        note(f"Precision of name matching plus profiling against the ontology: {len(approved)}/{len(proposals)}.")
        hits = [approved_relationship(p["proposed_reference"], model) for p in approved]
        twice = sorted(model["relationships"][i]["source"].split(".")[0] for i in set(hits) if hits.count(i) > 1)
        note(f"Recall: {len(set(hits))}/{len(model['relationships'])} approved relationships found; "
             f"found by more than one key: {', '.join(twice) or 'none'}.")

        section("The five the data cannot rule out")
        for p in proposals:
            if not p["declared_foreign_key"]:
                note(f"{p['proposed_reference']}")
                note(f"  {WHY_WRONG[p['proposed_reference']]}")
        note("True but out of scope: inventory.component_id -> components.component_id")
        note("(a real reference that no competency question needs).")
        note("Every proposal keeps status 'proposed'. Nothing here calls a language model.")


if __name__ == "__main__":
    main()
