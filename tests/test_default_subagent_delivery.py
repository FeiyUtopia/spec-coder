import unittest
from pathlib import Path
from test_stage_loading import instruction_text, section


ROOT = Path(__file__).resolve().parents[1]


class DefaultSubagentDeliveryContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.delivery = instruction_text(ROOT / "skills" / "delivery-coder" / "SKILL.md").lower()

    def test_delivery_uses_two_direct_reviewers_by_default(self) -> None:
        for phrase in (
            "delegates review by default",
            "standards reviewer",
            "spec reviewer",
            "direct layer-2",
            "delegation_allowed = false",
            "must not spawn",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.delivery)
        self.assertNotIn("route optional delegated work", self.delivery)

    def test_opt_out_and_spawn_fallback_run_both_axes_locally(self) -> None:
        for phrase in (
            "review-specific opt-out",
            "request-wide opt-out",
            "standards axis",
            "spec axis",
            "main-local",
            "spawn unavailable",
            "delegated review was explicitly required",
            "blocker",
            "must not invoke",
            "code-review",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.delivery)

    def test_main_retains_findings_repair_verification_and_completion(self) -> None:
        for phrase in (
            "main authors",
            "final standards/spec conclusions",
            "repair judgment",
            "fresh verification",
            "delivery aggregation",
            "completion claim",
            "verification-before-completion",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.delivery)

    def test_delivery_loads_worker_heartbeat_routing(self) -> None:
        for phrase in (
            "progresssnapshot",
            "45-60 seconds",
            "phase change",
            "long command",
            "heartbeat-capability-unavailable",
            "heartbeat-overdue",
            "awaiting-heartbeat",
            "before or at dispatch",
            "missed interval",
            "completion authority",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.delivery)

        self.assertIn("standards reviewer", self.delivery)
        self.assertIn("spec reviewer", self.delivery)
        self.assertIn("read-only", self.delivery)

    def test_both_review_axes_keep_read_only_roles_under_each_heartbeat_capability(self) -> None:
        template = (ROOT / "references" / "worker-brief-template.md").read_text()
        common = section(template, "common-brief")
        reviewer = section(template, "role-additions").split("- **Reviewer:**", 1)[1]
        reviewer = reviewer.split("\n- **", 1)[0]
        for axis in ("standards", "spec"):
            for capability in ("heartbeat-ready", "heartbeat-capability-unavailable"):
                with self.subTest(axis=axis, capability=capability):
                    role = reviewer.replace("{standards |\n  spec}", axis)
                    brief = common + section(template, capability) + role
                    self.assertIn(f"`axis = {axis}`", brief)
                    self.assertIn("read-only; no edits, no staging, no commits", brief)
                    self.assertIn("assigned independent axis", brief)
                    self.assertIn("main authors final Standards/Spec conclusions", brief)
                    self.assertIn(f"Heartbeat capability: {capability}", brief)
                    if capability == "heartbeat-ready":
                        self.assertIn("Message destination/method:", brief)
                    else:
                        self.assertIn("return final evidence", brief)
                        self.assertNotIn("Message destination/method:", brief)

    def test_blinded_judge_brief_excludes_workspace_and_base(self) -> None:
        routing = (ROOT / "references/subagent-routing-contract.md").read_text()
        evaluation = routing.split("## Workflow Eval Execution", 1)[1].split("## Result Integration", 1)[0]
        judge = evaluation.split("Only after all candidate runs", 1)[1]
        self.assertIn("omit the common brief's workspace and base fields", judge)
        self.assertIn("applicable heartbeat block", judge)

    def test_workflow_eval_preserves_review_modes_and_main_authority(self) -> None:
        for phrase in (
            "only when the approved selection",
            "skill change",
            "workflow eval",
            "only after steps 6-7 are",
            "deterministic green",
            "does not replace either review axis",
            "main reads every candidate output",
            "authors the fail-closed verdict",
            "completion",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.delivery)


if __name__ == "__main__":
    unittest.main()
