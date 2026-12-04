import json
import unittest
from src.generate_logs import generate_events


class GeneratorTests(unittest.TestCase):
    def test_same_seed_is_deterministic(self):
        self.assertEqual(generate_events(42, 100), generate_events(42, 100))

    def test_different_seed_changes_output(self):
        self.assertNotEqual(generate_events(42, 50), generate_events(7, 50))

    def test_expected_categories_exist(self):
        types = {e["event_type"] for e in generate_events(42, 1000)}
        self.assertIn("auth.login.failure", types)
        self.assertIn("api.authorization.denied", types)
        self.assertIn("api.request", types)

    def test_records_are_serializable(self):
        for event in generate_events(42, 10):
            self.assertIn("event_id", event)
            self.assertIn("timestamp", event)
            json.dumps(event)


if __name__ == "__main__":
    unittest.main()
