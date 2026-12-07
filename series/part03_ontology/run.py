import copy

from forgeworks import graph, projection
from forgeworks.governance import validate_mappings, validate_ontology
from forgeworks.semantics import ANALYST, execute_plan

from series._common import fixtures, note, refused, section, table, title


def main() -> None:
    title(3, "Ontology Is Not a Graph Database")
    model = validate_ontology()
    section(f"The ontology, version {model['version']}: types and keys")
    table(["type", "key"], model["keys"].items())

    section("Approved relationships")
    table(["from", "predicate", "to", "cardinality", "impact flows", "maps to"],
          [(r["from"], r["predicate"], r["to"], r["cardinality"], r["impact_direction"], r["source"])
           for r in model["relationships"]])
    note("Competency questions:")
    for question in model["competency_questions"]:
        note(f"  - {question}")

    with fixtures() as con:
        section("A validated catalog, not a reasoner")
        note(f"mappings checked against the live schema: {len(validate_mappings(con))}")
        draft = copy.deepcopy(model)
        draft["relationships"][0]["source"] = "vendors.supplier_id"
        note("mapping to a table that does not exist -> " + refused(lambda: validate_mappings(con, draft)))
        draft = copy.deepcopy(model)
        draft["relationships"][0]["status"] = "proposed"
        note("relationship nobody approved       -> " + refused(lambda: validate_ontology(model=draft)))
        note("Not checked here: inference, contradictions, cardinality (database keys enforce only part of it).")

        section("The semantic model does not know what a component is")
        note(refused(lambda: execute_plan(con, {"metrics": ["open_order_value"], "group_by": "component_id"},
                                          ANALYST)))

        section("The same ontology, two implementations")
        by_join = [(l["order_id"], l["line_id"]) for l in graph.connected_open_lines(con, "CMP-9")]
        by_edges = projection.connected_open_line_keys(con, "CMP-9")
        table(["implementation", "open lines depending on CMP-9"],
              [("hand-written four-table SQL join", by_join),
               (f"walk over {len(projection.edges(con))} edges generated from the model", by_edges)])
        note(f"agree: {by_join == by_edges}")

        section("A changed policy shows up as drift")
        drifted = copy.deepcopy(model)
        rule = next(r for r in drifted["relationships"] if r["predicate"] == "REFERENCES")
        rule["impact_direction"] = "forward"
        by_drifted = projection.connected_open_line_keys(con, "CMP-9", drifted)
        table(["REFERENCES impact flows", "walk finds", "join finds", "agree"],
              [("reverse (approved)", by_edges, by_join, by_edges == by_join),
               ("forward (changed)", by_drifted, by_join, by_drifted == by_join)])
        note("The walk follows the model; the join has the path written into its SQL. The test flags the difference.")


if __name__ == "__main__":
    main()
