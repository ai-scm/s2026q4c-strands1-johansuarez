import unittest
from unittest.mock import patch

from src.rag.vector_store import split_document
from src.tools.tours import retrieve_tours


class TestRAG(unittest.TestCase):

    def test_split_document(self):

        text = """
# Tour Directory

### Operator A
Specialty: Whale watching

### Operator B
Specialty: Bicycle tours
"""

        chunks = split_document(text)

        self.assertEqual(len(chunks), 2)
        self.assertIn("Whale watching", chunks[0])
        self.assertIn("Bicycle tours", chunks[1])

    @patch("src.tools.tours.generate_embeddings")
    @patch("src.tools.tours.get_collection")
    def test_retrieve_tours(
        self,
        mock_get_collection,
        mock_embeddings
    ):
        collection = mock_get_collection.return_value
        collection.count.return_value = 1

        mock_embeddings.return_value = [
            [0.1, 0.2, 0.3]
        ]

        collection.query.return_value = {
            "documents": [
                ["Puget Sound Express: Whale watching"]
            ],
            "metadatas": [
                [{"source": "tours.txt"}]
            ],
            "distances": [[0.15]]
        }

        result = retrieve_tours("Whale watching")

        self.assertEqual(len(result["results"]), 1)

        self.assertIn(
            "Puget Sound Express",
            result["results"][0]["content"]
        )

        self.assertEqual(
            result["results"][0]["source"],
            "tours.txt"
        )

        mock_embeddings.assert_called_once_with(
            ["Whale watching"],
            is_query=True
        )

    @patch("src.tools.tours.get_collection")
    def test_empty_knowledge_base(
        self,
        mock_get_collection
    ):
        collection = mock_get_collection.return_value
        collection.count.return_value = 0

        result = retrieve_tours("Whale watching")

        self.assertIn("error", result)

        collection.query.assert_not_called()


if __name__ == "__main__":
    unittest.main()