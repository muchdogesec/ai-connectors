import unittest

from check_claude_tools import catalog_errors


class RequiredWriteToolTests(unittest.TestCase):
    def test_catalog_must_advertise_each_required_tool_as_writable(self):
        subscribe = {
            "name": "subscribe_to_feed",
            "title": "Subscribe to feed",
            "annotations": {"readOnlyHint": False, "destructiveHint": True},
        }
        unsubscribe = {
            "name": "unsubscribe_from_feed",
            "title": "Unsubscribe from feed",
            "annotations": {"readOnlyHint": False, "destructiveHint": True},
        }
        required = ("subscribe_to_feed", "unsubscribe_from_feed")

        self.assertEqual(
            catalog_errors({"result": {"tools": [subscribe, unsubscribe]}}, required),
            [],
        )
        self.assertEqual(
            catalog_errors({"tools": [subscribe]}, required),
            ["unsubscribe_from_feed must be advertised as a write tool."],
        )
        unsubscribe["annotations"] = {"readOnlyHint": True}
        self.assertEqual(
            catalog_errors({"tools": [subscribe, unsubscribe]}, required),
            ["unsubscribe_from_feed must be advertised as a write tool."],
        )
