import unittest
import json
import random
from pathlib import Path
from suyluan.inference import backward, forward


def rule(key, conditions, conclusion, active=True):
    return dict(id=key, conditions=conditions, conclusion=conclusion, active=active)


class InferenceTests(unittest.TestCase):
    def test_both_algorithms_agree_on_catalog(self):
        catalog = json.loads((Path(__file__).resolve().parent.parent / "knowledge" / "catalog.json").read_text(encoding="utf-8"))
        rng = random.Random(31)
        for _ in range(16):
            facts = {p["id"]: rng.choice([True, False, None]) for p in catalog["propositions"]}
            closure = forward(facts, catalog["rules"])["derived"]
            for goal in catalog["conclusions"]:
                proof = backward(facts, catalog["rules"], goal["id"])
                self.assertEqual(proof["status"] == "proven", goal["id"] in closure, goal["id"])

    def test_forward_chain_and_explanation(self):
        result = forward({"A": True, "B": True}, [rule("R2", ["C"], "D"), rule("R1", ["A", "B"], "C")])
        self.assertEqual(result["derived"], ["C", "D"])
        self.assertEqual([s["ruleId"] for s in result["trace"]], ["R1", "R2"])

    def test_unknown_is_not_negation(self):
        rules = [rule("R1", ["¬A"], "B")]
        self.assertEqual(forward({"A": None}, rules)["derived"], [])
        self.assertEqual(forward({}, rules)["derived"], [])
        self.assertEqual(forward({"A": False}, rules)["derived"], ["B"])

    def test_inactive_rule_does_not_fire(self):
        self.assertEqual(forward({"A": True}, [rule("R1", ["A"], "B", False)])["derived"], [])

    def test_cycles_terminate(self):
        rules = [rule("R1", ["B"], "A"), rule("R2", ["A"], "B")]
        self.assertEqual(forward({}, rules)["derived"], [])
        self.assertEqual(backward({}, rules, "A")["status"], "unknown")
        self.assertEqual(forward({"A": True}, rules)["derived"], ["B"])

    def test_alternative_after_cycle_can_prove(self):
        rules = [rule("R1", ["B"], "A"), rule("R2", ["A"], "B"), rule("R3", ["C"], "B")]
        result = backward({"C": True}, rules, "A")
        self.assertEqual(result["status"], "proven")
        self.assertEqual(result["derived"], ["A", "B"])
        self.assertEqual([s["ruleId"] for s in result["trace"]], ["R3", "R1"])

    def test_backward_chain_and_missing(self):
        rules = [rule("R1", ["A", "B"], "C"), rule("R2", ["C", "D"], "E")]
        result = backward({"A": True, "D": True}, rules, "E")
        self.assertEqual(result["status"], "unknown")
        self.assertEqual(result["missing"], ["B"])
        self.assertEqual(backward({"A": True, "B": True, "D": True}, rules, "E")["status"], "proven")

    def test_failed_implication_does_not_negate_goal(self):
        result = backward({"A": False}, [rule("R1", ["A"], "B")], "B")
        self.assertEqual(result["status"], "not_proven")
        self.assertEqual(result["missing"], [])
        self.assertNotIn("¬B", result["derived"])

    def test_backward_explicit_negative_condition(self):
        rules = [rule("R1", ["¬A", "B"], "C")]
        self.assertEqual(backward({"A": False, "B": True}, rules, "C")["status"], "proven")
        self.assertEqual(backward({"B": True}, rules, "C")["missing"], ["¬A"])
        self.assertEqual(backward({"A": True, "B": True}, rules, "C")["status"], "not_proven")

    def test_multiple_supports_and_conflict(self):
        rules = [rule("R1", ["A"], "B"), rule("R2", ["C"], "B"), rule("R3", ["A"], "¬B")]
        result = forward({"A": True, "C": True}, rules)
        self.assertEqual(result["conflicts"], ["B"])
        self.assertEqual(len(result["trace"]), 3)
        self.assertFalse(result["trace"][1]["new"])


if __name__ == "__main__":
    unittest.main()
