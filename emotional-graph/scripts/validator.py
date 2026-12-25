import json
import re
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

GRAPH_FILE = Path(__file__).parent.parent / "graph" / "graph.json"

VALID_INTRA_RELATIONSHIPS = {
    "1": {"complementarity", "conflict", "conditional", "neutral"},
    "2": {"triggers", "suppresses", "co_occurs"},
    "3": {"potentiates", "inhibits", "correlates"},
    "4": {"escalates", "substitutes", "inhibits"}
}

VALID_STATUSES = {"confirmed", "provisional"}
VALID_RESEARCH_SUPPORT = {"strong", "moderate", "weak"}
VALID_INTER_TYPES = {"activates", "sensitises", "expresses_as", "modulates", "reinforces", "shapes"}
VALID_ACTIVATE_SUBTYPES = {"threat", "deprivation", "satisfaction", "activation", "exposure", "violation", "loss", "existential_threat", "chronic_violation"}
VALID_SENSITISE_SUBTYPES = {"lowers_threshold", "raises_threshold", "amplifies", "dampens"}
VALID_MODULATE_EFFECTS = {"amplifies", "suppresses"}
VALID_BASIS = {"research", "judgement"}
VALID_MOVE_EFFECTS = {"generates", "reinforces", "suppresses"}
CONDITION_TERM = re.compile(r"^(high|low) ([A-Z]{3})$")


def load_graph(path):
    with open(path) as f:
        return json.load(f)


def get_all_node_ids(graph):
    ids = {}
    for layer_id, layer in graph.get("layers", {}).items():
        ids[layer_id] = set(layer.get("nodes", {}).keys())
    return ids


def validate_node(node_id, node, layer_id):
    errors = []
    if not node.get("name"):
        errors.append(f"[L{layer_id}/{node_id}] Missing 'name'")
    if not node.get("description"):
        errors.append(f"[L{layer_id}/{node_id}] Missing 'description'")
    if node.get("status") not in VALID_STATUSES:
        errors.append(f"[L{layer_id}/{node_id}] Invalid status '{node.get('status')}'")
    if layer_id == "1" and node.get("research_support") not in VALID_RESEARCH_SUPPORT:
        errors.append(f"[L{layer_id}/{node_id}] Invalid research_support '{node.get('research_support')}'")
    if node.get("id") and node.get("id") != node_id:
        errors.append(f"[L{layer_id}/{node_id}] id field '{node.get('id')}' does not match key")
    return errors


def validate_intra_edge(edge, layer_id, node_ids, index):
    errors = []
    prefix = f"[L{layer_id}/IntraEdge{index}]"
    valid_rels = VALID_INTRA_RELATIONSHIPS.get(layer_id, set())

    source = edge.get("source")
    target = edge.get("target")
    rel = edge.get("relationship")

    if not source:
        errors.append(f"{prefix} Missing 'source'")
    elif source not in node_ids:
        errors.append(f"{prefix} Source '{source}' not in layer {layer_id} nodes")

    if not target:
        errors.append(f"{prefix} Missing 'target'")
    elif target not in node_ids:
        errors.append(f"{prefix} Target '{target}' not in layer {layer_id} nodes")

    if source and target and source == target:
        errors.append(f"{prefix} Self-loop on '{source}'")

    if rel not in valid_rels:
        errors.append(f"{prefix} Invalid relationship '{rel}' for layer {layer_id}. Valid: {valid_rels}")

    if rel == "conditional" and not edge.get("condition"):
        errors.append(f"{prefix} Conditional edge missing 'condition'")

    if layer_id in ("1",) and not edge.get("mechanism"):
        errors.append(f"{prefix} Missing 'mechanism'")

    return errors


def check_duplicate_edges(edges, layer_id):
    errors = []
    seen = set()
    for i, edge in enumerate(edges):
        source = edge.get("source", "")
        target = edge.get("target", "")
        rel = edge.get("relationship", "")
        key = (tuple(sorted([source, target])), rel)
        if key in seen:
            errors.append(f"[L{layer_id}/IntraEdge{i}] Duplicate edge ({rel}) between '{source}' and '{target}'")
        seen.add(key)
    return errors


def validate_layer(layer_id, layer):
    errors = []
    nodes = layer.get("nodes", {})
    node_ids = set(nodes.keys())

    for node_id, node in nodes.items():
        errors.extend(validate_node(node_id, node, layer_id))

    intra_edges = layer.get("edges", {}).get("intra_layer", [])
    for i, edge in enumerate(intra_edges):
        errors.extend(validate_intra_edge(edge, layer_id, node_ids, i))
    errors.extend(check_duplicate_edges(intra_edges, layer_id))

    return errors


def validate_inter_layer_edges(graph, all_node_ids):
    errors = []
    inter = graph.get("inter_layer_edges", {})

    drive_ids = all_node_ids.get("1", set())
    state_ids = all_node_ids.get("2", set())
    trait_ids = all_node_ids.get("3", set())
    behaviour_ids = all_node_ids.get("4", set())

    for i, edge in enumerate(inter.get("drive_to_state", [])):
        prefix = f"[Inter/DriveState{i}]"
        if edge.get("drive") not in drive_ids:
            errors.append(f"{prefix} Drive '{edge.get('drive')}' not in Layer 1")
        if edge.get("state") not in state_ids:
            errors.append(f"{prefix} State '{edge.get('state')}' not in Layer 2")
        if edge.get("sub_type") not in VALID_ACTIVATE_SUBTYPES:
            errors.append(f"{prefix} Invalid sub_type '{edge.get('sub_type')}'")

    for i, edge in enumerate(inter.get("trait_to_state", [])):
        prefix = f"[Inter/TraitState{i}]"
        if edge.get("trait") not in trait_ids:
            errors.append(f"{prefix} Trait '{edge.get('trait')}' not in Layer 3")
        if edge.get("state") not in state_ids:
            errors.append(f"{prefix} State '{edge.get('state')}' not in Layer 2")
        if edge.get("sub_type") not in VALID_SENSITISE_SUBTYPES:
            errors.append(f"{prefix} Invalid sub_type '{edge.get('sub_type')}'")

    for i, edge in enumerate(inter.get("state_to_behaviour", [])):
        prefix = f"[Inter/StateBehaviour{i}]"
        if edge.get("state") not in state_ids:
            errors.append(f"{prefix} State '{edge.get('state')}' not in Layer 2")
        if edge.get("behaviour") not in behaviour_ids:
            errors.append(f"{prefix} Behaviour '{edge.get('behaviour')}' not in Layer 4")
        if not edge.get("trait_condition"):
            errors.append(f"{prefix} Missing 'trait_condition'")

    for i, edge in enumerate(inter.get("trait_to_behaviour_modulation", [])):
        prefix = f"[Inter/TraitBehaviour{i}]"
        if edge.get("trait") not in trait_ids:
            errors.append(f"{prefix} Trait '{edge.get('trait')}' not in Layer 3")
        if edge.get("behaviour") not in behaviour_ids:
            errors.append(f"{prefix} Behaviour '{edge.get('behaviour')}' not in Layer 4")
        if edge.get("effect") not in VALID_MODULATE_EFFECTS:
            errors.append(f"{prefix} Invalid effect '{edge.get('effect')}'")

    for i, edge in enumerate(inter.get("feedback_behaviour_to_state", [])):
        prefix = f"[Inter/FeedbackB2S{i}]"
        if edge.get("behaviour") not in behaviour_ids:
            errors.append(f"{prefix} Behaviour '{edge.get('behaviour')}' not in Layer 4")
        if edge.get("state") not in state_ids:
            errors.append(f"{prefix} State '{edge.get('state')}' not in Layer 2")
        if edge.get("mode") != "longitudinal":
            errors.append(f"{prefix} Feedback edge must have mode 'longitudinal'")

    for i, edge in enumerate(inter.get("feedback_state_to_trait", [])):
        prefix = f"[Inter/FeedbackS2T{i}]"
        if edge.get("state") not in state_ids:
            errors.append(f"{prefix} State '{edge.get('state')}' not in Layer 2")
        if edge.get("trait") not in trait_ids:
            errors.append(f"{prefix} Trait '{edge.get('trait')}' not in Layer 3")
        if edge.get("mode") != "longitudinal":
            errors.append(f"{prefix} Feedback edge must have mode 'longitudinal'")

    return errors


def condition_terms(condition):
    """Split 'high A + low B or high C' into its terms. Text in brackets is a note."""
    text = re.sub(r"\(.*?\)", "", condition).strip()
    if text == "trait_invariant":
        return []
    return [term.strip() for option in text.split(" or ") for term in option.split(" + ")]


def validate_ordered_nodes(section, label):
    errors = []
    nodes = section.get("nodes", {})
    if not nodes:
        errors.append(f"[{label}] No nodes defined")
    for node_id, node in nodes.items():
        for field in ("name", "question"):
            if not node.get(field):
                errors.append(f"[{label}/{node_id}] Missing '{field}'")
    if sorted(n.get("order", 0) for n in nodes.values()) != list(range(1, len(nodes) + 1)):
        errors.append(f"[{label}] 'order' must run from 1 to {len(nodes)} with no repeats")
    return errors


def validate_counterparts(graph, all_node_ids):
    """Every behaviour is aimed at something, and every state has a route that needs no other person."""
    errors = []
    counterparts = graph.get("counterparts", {}).get("nodes", {})
    moves = graph.get("moves", {}).get("nodes", {})
    inter = graph.get("inter_layer_edges", {})
    states = all_node_ids.get("2", set())
    traits = all_node_ids.get("3", set())

    errors.extend(validate_ordered_nodes(graph.get("counterparts", {}), "Counterparts"))
    errors.extend(validate_ordered_nodes(graph.get("moves", {}), "Moves"))

    for move_id, move in moves.items():
        for target in move.get("not_for", []):
            if target not in counterparts:
                errors.append(f"[Moves/{move_id}] Unknown counterpart '{target}' in not_for")
        for term in move.get("traits", []):
            match = CONDITION_TERM.match(term)
            if not match or match.group(2) not in traits:
                errors.append(f"[Moves/{move_id}] Invalid trait '{term}'")

    for node_id, node in graph["layers"]["4"]["nodes"].items():
        if node.get("move") not in moves:
            errors.append(f"[L4/{node_id}] Missing or unknown move '{node.get('move')}'")
        if not node.get("targets"):
            errors.append(f"[L4/{node_id}] Missing 'targets'")
        for target in node.get("targets", []):
            if target not in counterparts:
                errors.append(f"[L4/{node_id}] Unknown counterpart '{target}'")
            elif target in moves.get(node.get("move"), {}).get("not_for", []):
                errors.append(f"[L4/{node_id}] Move '{node['move']}' does not apply to '{target}'")

    seen = set()
    for i, edge in enumerate(inter.get("state_to_move", [])):
        prefix = f"[Inter/StateMove{i}]"
        state, move = edge.get("state"), edge.get("move")
        if state not in states:
            errors.append(f"{prefix} State '{state}' not in Layer 2")
        if move not in moves:
            errors.append(f"{prefix} Unknown move '{move}'")
        if (state, move) in seen:
            errors.append(f"{prefix} Duplicate edge '{state}' to '{move}'")
        seen.add((state, move))
        if not edge.get("trait_condition"):
            errors.append(f"{prefix} Missing 'trait_condition'")
        for term in condition_terms(edge.get("trait_condition", "")):
            if term not in moves.get(move, {}).get("traits", []):
                errors.append(f"{prefix} '{term}' is not a trait that suits '{move}'")
        options = {option.strip() for option in edge.get("trait_condition", "").split(" or ")}
        for option in options:
            if option.startswith("high ") and "low " + option[5:] in options:
                errors.append(f"{prefix} '{edge['trait_condition']}' is true of almost anyone; use trait_invariant")
        if edge.get("basis") not in VALID_BASIS:
            errors.append(f"{prefix} Invalid basis '{edge.get('basis')}'")
        if edge.get("basis") == "research" and not edge.get("reference"):
            errors.append(f"{prefix} Basis is research but there is no reference")

    for state in sorted(states):
        for target in counterparts:
            routes = {m for s, m in seen if s == state and target not in moves.get(m, {}).get("not_for", [])}
            if len(routes) < 2:
                errors.append(f"[L2/{state}] Needs at least two moves for '{target}', has {len(routes)}")

    for i, edge in enumerate(inter.get("feedback_move_to_state", [])):
        prefix = f"[Inter/FeedbackM2S{i}]"
        if edge.get("move") not in moves:
            errors.append(f"{prefix} Unknown move '{edge.get('move')}'")
        if edge.get("state") not in states:
            errors.append(f"{prefix} State '{edge.get('state')}' not in Layer 2")
        if edge.get("effect") not in VALID_MOVE_EFFECTS:
            errors.append(f"{prefix} Invalid effect '{edge.get('effect')}'")
        if edge.get("mode") != "longitudinal":
            errors.append(f"{prefix} Feedback edge must have mode 'longitudinal'")
        if edge.get("basis") not in VALID_BASIS:
            errors.append(f"{prefix} Invalid basis '{edge.get('basis')}'")
        if edge.get("basis") == "research" and not edge.get("reference"):
            errors.append(f"{prefix} Basis is research but there is no reference")
    return errors


def validate_reach(graph, all_node_ids):
    """Every drive leads somewhere, every state has a cause, and nothing loops until feedback is on."""
    errors = []
    inter = graph.get("inter_layer_edges", {})
    activates = inter.get("drive_to_state", [])
    for drive in sorted(all_node_ids["1"] - {e.get("drive") for e in activates}):
        errors.append(f"[L1/{drive}] Leads to no state")
    for state in sorted(all_node_ids["2"] - {e.get("state") for e in activates}):
        errors.append(f"[L2/{state}] No drive activates it")

    before = {}
    def link(source, target):
        before.setdefault(target, set()).add(source)
    for e in activates:
        link(("1", e.get("drive")), ("2", e.get("state")))
    for e in inter.get("trait_to_state", []):
        link(("3", e.get("trait")), ("2", e.get("state")))
    for e in inter.get("state_to_behaviour", []):
        link(("2", e.get("state")), ("4", e.get("behaviour")))
    for e in inter.get("state_to_move", []):
        link(("2", e.get("state")), ("move", e.get("move")))
    for layer_id, layer in graph["layers"].items():
        for e in layer["edges"]["intra_layer"]:
            if e.get("relationship") in {"triggers", "suppresses", "potentiates", "inhibits", "escalates"}:
                link((layer_id, e.get("source")), (layer_id, e.get("target")))
    try:
        list(TopologicalSorter(before).static_order())
    except CycleError as error:
        errors.append(f"[Graph] Loop without feedback edges: {error.args[1]}")

    counts = graph["meta"].get("node_counts", {})
    actual = {"drives": len(all_node_ids["1"]), "states": len(all_node_ids["2"]), "traits": len(all_node_ids["3"]),
              "behaviours": len(all_node_ids["4"]), "moves": len(graph.get("moves", {}).get("nodes", {})),
              "counterparts": len(graph.get("counterparts", {}).get("nodes", {}))}
    if counts != actual:
        errors.append(f"[Meta] node_counts {counts} should be {actual}")
    return errors


def validate_discard_register(register):
    errors = []
    for i, entry in enumerate(register):
        if not entry.get("candidate"):
            errors.append(f"[Discard{i}] Missing 'candidate'")
        if not entry.get("reason"):
            errors.append(f"[Discard{i}] Missing 'reason'")
        dest = entry.get("destination", "")
        if not any(dest.startswith(f"Layer {n}") for n in ["1", "2", "3", "4"]) and not dest.startswith("None") and not dest.startswith("Merged") and not dest.startswith("Emergent") and not dest.startswith("Integration") and not dest.startswith("Context"):
            errors.append(f"[Discard{i}] Destination '{dest}' does not reference a valid layer or accepted value")
    return errors


def count_inter_edges(inter):
    total = 0
    for key, edges in inter.items():
        total += len(edges)
    return total


def validate_graph(graph):
    results = {"passed": True, "layers": {}, "inter_layer": {}, "discard": {}, "summary": {}}
    all_node_ids = get_all_node_ids(graph)

    for layer_id, layer in graph.get("layers", {}).items():
        errors = validate_layer(layer_id, layer)
        node_count = len(layer.get("nodes", {}))
        edge_count = len(layer.get("edges", {}).get("intra_layer", []))
        results["layers"][layer_id] = {
            "name": layer.get("name"),
            "nodes": node_count,
            "intra_edges": edge_count,
            "errors": errors,
            "status": "PASS" if not errors else "FAIL"
        }
        if errors:
            results["passed"] = False

    inter_errors = validate_inter_layer_edges(graph, all_node_ids)
    inter_errors += validate_counterparts(graph, all_node_ids)
    inter_errors += validate_reach(graph, all_node_ids)
    inter_edge_count = count_inter_edges(graph.get("inter_layer_edges", {}))
    results["inter_layer"] = {
        "total_edges": inter_edge_count,
        "errors": inter_errors,
        "status": "PASS" if not inter_errors else "FAIL"
    }
    if inter_errors:
        results["passed"] = False

    discard_errors = validate_discard_register(graph.get("discard_register", []))
    results["discard"] = {
        "entries": len(graph.get("discard_register", [])),
        "errors": discard_errors,
        "status": "PASS" if not discard_errors else "FAIL"
    }
    if discard_errors:
        results["passed"] = False

    total_errors = (
        sum(len(v["errors"]) for v in results["layers"].values())
        + len(inter_errors)
        + len(discard_errors)
    )

    total_nodes = sum(v["nodes"] for v in results["layers"].values())
    total_intra = sum(v["intra_edges"] for v in results["layers"].values())

    results["summary"] = {
        "overall": "PASS" if results["passed"] else "FAIL",
        "total_errors": total_errors,
        "total_nodes": total_nodes,
        "total_intra_edges": total_intra,
        "total_inter_edges": inter_edge_count
    }

    return results


def print_results(results):
    print("\n" + "=" * 60)
    print("EMOTIONAL GRAPH VALIDATOR")
    print("=" * 60)

    for layer_id, lr in results["layers"].items():
        sym = "✓" if lr["status"] == "PASS" else "✗"
        print(f"\n{sym} Layer {layer_id}: {lr['name']}")
        print(f"  Nodes: {lr['nodes']} | Intra-layer edges: {lr['intra_edges']}")
        for e in lr["errors"]:
            print(f"  ERROR: {e}")

    il = results["inter_layer"]
    sym = "✓" if il["status"] == "PASS" else "✗"
    print(f"\n{sym} Inter-layer edges, moves and counterparts ({il['total_edges']} edges)")
    for e in il["errors"]:
        print(f"  ERROR: {e}")

    dr = results["discard"]
    sym = "✓" if dr["status"] == "PASS" else "✗"
    print(f"\n{sym} Discard register ({dr['entries']} entries)")
    for e in dr["errors"]:
        print(f"  ERROR: {e}")

    s = results["summary"]
    print("\n" + "-" * 60)
    print(f"RESULT: {s['overall']}")
    print(f"Total errors: {s['total_errors']}")
    print(f"Total nodes: {s['total_nodes']} | Intra-edges: {s['total_intra_edges']} | Inter-edges: {s['total_inter_edges']}")
    print("=" * 60 + "\n")


def main():
    path = GRAPH_FILE
    if len(sys.argv) > 1:
        path = Path(sys.argv[1])
    if not path.exists():
        print(f"Error: graph file not found at {path}")
        sys.exit(1)
    graph = load_graph(path)
    results = validate_graph(graph)
    print_results(results)
    sys.exit(0 if results["passed"] else 1)


if __name__ == "__main__":
    main()
