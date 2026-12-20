import unittest
from unittest.mock import patch

from llm import generate_answer
from exceptions import ConfigurationError, LLMError


class TestLLMErrors(unittest.TestCase):

    def setUp(self):
        self.query = "Where is Nottingham?"
        self.results = [
            {
                "title": "Nottingham",
                "url": "https://example.com",
                "content": "Nottingham is a city in England.",
                "score": 0.95
            }
        ]

    @patch("llm.API_KEY", "mock-api-key")
    @patch("llm.genai.Client")
    def test_successful_generation(self, mock_client):
        mock_create = mock_client.return_value.interactions.create
        mock_create.return_value.output_text = "Nottingham is in England [1]."

        answer = generate_answer(self.query, self.results)

        self.assertEqual(answer, "Nottingham is in England [1].")
        mock_create.assert_called_once()

    @patch("llm.API_KEY", "mock-api-key")
    @patch("llm.genai.Client")
    def test_rate_limit(self, mock_client):
        error = RuntimeError("Resource exhausted")
        error.status_code = 429

        mock_client.return_value.interactions.create.side_effect = error

        with self.assertRaises(LLMError) as context:
            generate_answer(self.query, self.results)

        self.assertIn("rate limit", str(context.exception))

    @patch("llm.API_KEY", "mock-api-key")
    @patch("llm.genai.Client")
    def test_empty_response(self, mock_client):
        mock_client.return_value.interactions.create.return_value.output_text = ""

        with self.assertRaises(LLMError):
            generate_answer(self.query, self.results)

    @patch("llm.API_KEY", None)
    @patch("llm.genai.Client")
    def test_missing_api_key(self, mock_client):
        with self.assertRaises(ConfigurationError):
            generate_answer(self.query, self.results)

        mock_client.assert_not_called()


if __name__ == "__main__":
    unittest.main()