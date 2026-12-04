"""Offline regressions for the bundled text evaluator."""

from collections import Counter
from unittest import TestCase

from evaluator import AgentEvaluator, EvaluationRunner, ProductionMonitor, TestSet


class EvaluationTests(TestCase):
    def setUp(self):
        self.evaluator = AgentEvaluator()

    def test_empty_response_fails_with_or_without_oracle(self):
        for text in ("", "\n  "):
            for check in (None, lambda *_: True):
                result = self.evaluator.evaluate({"input": "Book a table"}, text, outcome_check=check)
                self.assertEqual(result["status"], "failed")
                self.assertFalse(result["passed"])
                self.assertEqual(result["overall_score"], 0)

    def test_plausible_response_with_no_reference_is_ungraded(self):
        task = {"requirements": ["Booked"], "input": "Book a table"}
        result = self.evaluator.evaluate(task, "Booked", tool_calls=[])
        self.assertEqual(result["status"], "ungraded")
        self.assertFalse(result["passed"])
        self.assertEqual(result["dimension_scores"]["completeness"]["score"], 1)

    def test_exact_reference_rejects_negation_or_extra_words(self):
        task = {"expected": {"type": "fact", "answer": "Paris"}}
        self.assertTrue(self.evaluator.evaluate(task, "  PARIS  ")["passed"])
        self.assertFalse(self.evaluator.evaluate(task, "It is not Paris.")["passed"])

    def test_matching_text_alone_does_not_validate_extra_requirements_or_citations(self):
        for extra in ({"requirements": ["verify authorship"]}, {"requires_citations": True}):
            task = {"expected": {"answer": "Source [1]"}, **extra}
            self.assertEqual(self.evaluator.evaluate(task, "Source [1]")["status"], "ungraded")

    def test_stateful_case_needs_independent_evidence_even_with_matching_text(self):
        task = {"requires_outcome": True, "expected": {"answer": "Booked"}}
        self.assertEqual(self.evaluator.evaluate(task, "Booked")["status"], "ungraded")
        self.assertFalse(self.evaluator.evaluate(task, "Booked", outcome_check=lambda *_: False)["passed"])
        self.assertFalse(self.evaluator.evaluate(task, "Declined", outcome_check=lambda *_: True)["passed"])

    def test_run_measures_state_and_detects_duplicate(self):
        cases = TestSet("replay")
        cases.add_test({"name": "book", "operation": "guest-1", "requires_outcome": True})
        cases.add_test({"name": "replay", "operation": "guest-1", "requires_outcome": True})
        records = Counter()

        def execute(case):
            records[case["operation"]] += 1
            return "Booked"

        def check(case, output):
            return output == "Booked" and records[case["operation"]] == 1

        summary = EvaluationRunner(self.evaluator, cases, execute, outcome_check=check).run_all()
        self.assertEqual((summary["passed"], summary["failed"]), (1, 1))
        self.assertEqual(summary["failures"][0]["test"], "replay")

    def test_no_executor_does_not_fabricate_observations(self):
        cases = TestSet("examples").create_standard_tests()
        runner = EvaluationRunner(self.evaluator, cases)
        summary = runner.run_all()
        self.assertEqual((summary["not_run"], summary["passed"], summary["failed"]), (3, 0, 0))
        self.assertTrue(all(row["output"] is None for row in runner.results))

    def test_capture_reports_separate_status_and_coverage(self):
        cases = TestSet("observed")
        cases.add_test({"name": "exact", "expected": {"answer": "OK"}, "observed_output": "ok"})
        cases.add_test({"name": "no oracle", "observed_output": "ok"})
        cases.add_test({"name": "missing"})
        summary = EvaluationRunner(self.evaluator, cases).run_all()
        self.assertEqual((summary["passed"], summary["ungraded"], summary["not_run"]), (1, 1, 1))
        self.assertAlmostEqual(summary["pass_rate"], 1 / 3)

    def test_invalid_check_result_or_execution_error_is_visible(self):
        with self.assertRaises(TypeError):
            self.evaluator.evaluate({}, "Saved", outcome_check=lambda *_: "false")

        def broken(case):
            raise RuntimeError("fixture unavailable")

        with self.assertRaises(RuntimeError):
            EvaluationRunner(self.evaluator, TestSet("s"), broken).run_test({"name": "x"})

    def test_monitor_reports_ungraded_separately(self):
        monitor = ProductionMonitor()
        monitor.record_sample("Book", "Sure", self.evaluator.evaluate({}, "Sure"))
        self.assertEqual(monitor.get_metrics()["status"], "insufficient_data")
        monitor.record_sample("Capital", "Paris", self.evaluator.evaluate({}, "Paris", {"answer": "Paris"}))
        m = monitor.get_metrics()
        self.assertEqual((m["sample_count"], m["evaluated"], m["ungraded"], m["pass_rate"]), (2, 1, 1, 1))
