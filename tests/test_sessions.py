import json
import unittest
from unittest.mock import patch

from src.sessions import (
    get_session_history,
    update_session_history
)


class TestSessions(unittest.TestCase):

    @patch("src.sessions.get_table")
    def test_existing_session(self, mock_get_table):
        messages = [
            {
                "role": "user",
                "content": [
                    {"text": "I want to visit Seattle"}
                ]
            }
        ]

        table = mock_get_table.return_value

        table.get_item.return_value = {
            "Item": {
                "sessionID": "123",
                "messages": json.dumps(messages)
            }
        }

        result = get_session_history("123")

        self.assertEqual(result, messages)

        table.get_item.assert_called_once_with(
            Key={"sessionID": "123"},
            ConsistentRead=True
        )

    @patch("src.sessions.get_table")
    def test_new_session(self, mock_get_table):
        table = mock_get_table.return_value

        table.get_item.return_value = {}

        result = get_session_history("456")

        self.assertEqual(result, [])

    @patch("src.sessions.get_table")
    def test_update_session(self, mock_get_table):
        messages = [
            {
                "role": "user",
                "content": [
                    {"text": "Hello"}
                ]
            }
        ]

        table = mock_get_table.return_value

        update_session_history("123", messages)

        table.put_item.assert_called_once_with(
            Item={
                "sessionID": "123",
                "messages": json.dumps(
                    messages,
                    ensure_ascii=False
                )
            }
        )


if __name__ == "__main__":
    unittest.main()