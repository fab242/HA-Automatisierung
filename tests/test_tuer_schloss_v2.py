"""Statische Sicherheitsregression für PR #9.

Ausführung lokal: python -m unittest discover -s tests -p 'test_tuer_schloss_v2.py'
Benötigt PyYAML (pip install pyyaml). Keine HA-Verbindung, keine Motorbefehle.
"""
from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
AUTOMATION = ROOT / "automations" / "Tür_Schloss - Steuerung - v2.0.yaml"
SCRIPT = ROOT / "scripts" / "Tür_Schloss - Korrektur - v2.0.yaml"


class TuerSchlossStaticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.automation = yaml.safe_load(AUTOMATION.read_text(encoding="utf-8"))
        cls.script = yaml.safe_load(SCRIPT.read_text(encoding="utf-8"))

    def test_stable_automation_identity_and_triggers(self):
        a = self.automation
        self.assertEqual(a["id"], "tur_halb_verschlossen_bereinigen")
        self.assertEqual(a["mode"], "parallel")
        self.assertEqual({t["id"] for t in a["triggers"]},
                         {"schloss_halb_verschlossen", "zuhause_verlassen"})
        state = next(t for t in a["triggers"] if t["id"] == "schloss_halb_verschlossen")
        self.assertEqual(state["for"], {"seconds": 30})

    def test_return_mode_is_independent(self):
        branches = self.automation["actions"][0]["choose"]
        self.assertEqual(branches[0]["conditions"][0]["id"], "zuhause_verlassen")
        self.assertEqual(branches[0]["sequence"][0]["action"], "input_boolean.turn_on")
        self.assertEqual(branches[1]["sequence"][0]["action"], "script.turn_on")
        self.assertEqual(branches[1]["sequence"][0]["target"]["entity_id"],
                         "script.tur_schloss_korrektur")

    def test_exclusive_script_and_persistent_cooldown(self):
        s = self.script
        self.assertEqual(s["mode"], "single")
        self.assertNotIn("continue_on_error", s)
        guards = s["sequence"][:3]
        self.assertEqual([g["condition"] for g in guards],
                         ["state", "template", "template"])
        self.assertIn("elapsed >= 300", guards[2]["value_template"])

    def test_no_motor_means_no_timestamp_and_no_delay(self):
        choose = self.script["sequence"][3]
        self.assertEqual(set(choose), {"choose"})
        self.assertNotIn("default", choose)
        self.assertEqual(len(choose["choose"]), 2)
        for branch in choose["choose"]:
            self.assertEqual([step.get("action", "delay") for step in branch["sequence"]],
                             ["input_datetime.set_datetime", branch["sequence"][1]["action"], "delay"])
            self.assertEqual(branch["sequence"][2]["delay"], {"minutes": 5})
            self.assertTrue(any(c.get("entity_id") ==
                                "binary_sensor.wohnungstur_halb_verschlossen"
                                and c.get("state") == "on"
                                for c in branch["conditions"]))
        self.assertEqual([b["sequence"][1]["action"] for b in choose["choose"]],
                         ["lock.unlock", "lock.lock"])

    def test_unknown_presence_never_selects_motor_branch(self):
        branches = self.script["sequence"][3]["choose"]
        self.assertEqual(branches[0]["conditions"][1]["state"], "home")
        absent = branches[1]["conditions"][1]["value_template"]
        for excluded in ("home", "unknown", "unavailable"):
            self.assertIn("'" + excluded + "'", absent)

    def test_no_top_level_delay_or_timestamp(self):
        for step in self.script["sequence"]:
            self.assertNotIn("delay", step)
            self.assertNotEqual(step.get("action"), "input_datetime.set_datetime")


if __name__ == "__main__":
    unittest.main()
