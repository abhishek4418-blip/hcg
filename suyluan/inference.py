"""Propositional Horn inference. Missing facts never mean false."""
from __future__ import annotations


def literal(value: str) -> str:
    value = value.strip()
    if value.startswith("!"):
        value = "¬" + value[1:]
    if value.startswith("¬¬"):
        raise ValueError("Phủ định kép không được hỗ trợ trong luật Horn.")
    return value


def opposite(value: str) -> str:
    return value[1:] if value.startswith("¬") else "¬" + value


def known_literals(facts: dict) -> set[str]:
    return {key if value is True else "¬" + key for key, value in facts.items() if type(value) is bool}


def enabled(rules):
    return [dict(r, conditions=[literal(c) for c in r["conditions"]], conclusion=literal(r["conclusion"]))
            for r in rules if r.get("active", True)]


def forward(facts: dict, rules: list[dict]) -> dict:
    rules = enabled(rules)
    initial = known_literals(facts)
    known = set(initial)
    trace, used = [], set()
    # Every rule fires at most once. Finite closure also terminates with cycles.
    changed = True
    while changed:
        changed = False
        for rule in rules:
            if rule["id"] in used or not set(rule["conditions"]).issubset(known):
                continue
            head = rule["conclusion"]
            is_new = head not in known
            trace.append({"ruleId": rule["id"], "name": rule.get("name", ""),
                          "conditions": rule["conditions"], "conclusion": head, "new": is_new})
            used.add(rule["id"])
            if is_new:
                known.add(head)
                changed = True
    conflicts = sorted(x for x in known if not x.startswith("¬") and opposite(x) in known)
    return {"mode": "forward", "derived": sorted(known - initial), "known": sorted(known),
            "trace": trace, "conflicts": conflicts}


def backward(facts: dict, rules: list[dict], goal: str) -> dict:
    rules = enabled(rules)
    known = known_literals(facts)
    indexed: dict[str, list] = {}
    for rule in rules:
        indexed.setdefault(rule["conclusion"], []).append(rule)

    visits = 0

    def prove(target, path):
        nonlocal visits
        visits += 1
        node = {"literal": target, "children": []}
        if visits > 4096:
            return dict(node, status="unknown", source="limit", missing=[])
        if target in known:
            return dict(node, status="proven", source="fact", missing=[])
        if opposite(target) in known:
            return dict(node, status="refuted", source="fact", missing=[])
        if target in path:
            return dict(node, status="unknown", source="cycle", missing=[])
        candidates = indexed.get(target, [])
        if not candidates:
            return dict(node, status="unknown", source="missing", missing=[target])
        attempts = []
        for rule in candidates:
            children = [prove(item, path | {target}) for item in rule["conditions"]]
            if all(child["status"] == "proven" for child in children):
                return dict(node, status="proven", source="rule", ruleId=rule["id"],
                            name=rule.get("name", ""), children=children, missing=[], alternatives=attempts)
            viable = all(child["status"] in ("proven", "unknown") for child in children)
            missing = sorted({item for child in children for item in child.get("missing", [])}) if viable else []
            attempts.append(dict(node, status="unknown" if viable else "not_proven", source="rule",
                                 ruleId=rule["id"], name=rule.get("name", ""), children=children, missing=missing))
        viable_attempts = [attempt for attempt in attempts if attempt["status"] == "unknown"]
        # A blocked implication does not prove the negation of its conclusion.
        return dict(node, status="unknown" if viable_attempts else "not_proven", source="alternatives",
                    alternatives=attempts, missing=sorted({m for a in viable_attempts for m in a["missing"]}))

    proof = prove(literal(goal), set())
    derived, trace, fired = set(), [], set()

    def collect(node):
        for child in node.get("children", []):
            collect(child)
        for child in node.get("alternatives", []):
            collect(child)
        if node["status"] == "proven" and node.get("source") == "rule":
            derived.add(node["literal"])
            if node["ruleId"] not in fired:
                trace.append({"ruleId": node["ruleId"], "name": node.get("name", ""),
                              "conditions": [c["literal"] for c in node["children"]],
                              "conclusion": node["literal"], "new": True})
                fired.add(node["ruleId"])

    collect(proof)
    return {"mode": "backward", "goal": literal(goal), "status": proof["status"], "proof": proof,
            "derived": sorted(derived), "trace": trace, "missing": proof["missing"], "conflicts": []}
