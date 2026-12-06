import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROUTE_SCRIPT = ROOT / "scripts" / "route.py"


class RouteCliTests(unittest.TestCase):
    def route(self, prompt):
        result = subprocess.run(
            [sys.executable, str(ROUTE_SCRIPT), prompt, "--json"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        return json.loads(result.stdout)

    def test_saas_settings_task_selects_build_guidance(self):
        result = self.route("build a SaaS billing settings page")

        self.assertEqual(result["mode"], "build")
        self.assertEqual(
            [item["id"] for item in result["load"][:2]],
            ["saas", "page-templates"],
        )

    def test_generic_landing_page_redesign_selects_identity_guidance(self):
        result = self.route("redesign this generic purple landing page")

        self.assertEqual(result["mode"], "redesign")
        self.assertEqual(result["load"][0]["id"], "identity-and-anti-slop")

    def test_review_and_audit_task_selects_testing_guidance(self):
        result = self.route("review and audit this page")

        self.assertEqual(result["mode"], "review")
        self.assertEqual(result["load"][0]["id"], "agent-ux-testing")

    def test_json_result_keeps_expected_top_level_shape(self):
        result = self.route("build a SaaS billing settings page")

        self.assertEqual(
            set(result),
            {"mode", "stack", "load", "also_consider", "always"},
        )
        self.assertEqual(result["always"], "SKILL.md")
        self.assertIsInstance(result["load"], list)


if __name__ == "__main__":
    unittest.main()
