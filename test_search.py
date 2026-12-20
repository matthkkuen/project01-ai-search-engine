import unittest
from unittest.mock import patch
import requests
from search import search_web
from exceptions import SearchError
from exceptions import ConfigurationError, SearchError


class TestSearchErrors(unittest.TestCase):

    @patch("search.API_KEY", "mock-api-key")
    @patch("search.requests.post")
    def test_timeout(self, mock_post):
        mock_post.side_effect = requests.exceptions.Timeout()

        with self.assertRaises(SearchError) as context:
            search_web("where is nottingham")

        self.assertIn("timed out", str(context.exception))

    @patch("search.API_KEY", "mock-api-key")
    @patch("search.requests.post")
    def test_rate_limit(self, mock_post):

        response = requests.Response()
        response.status_code = 429
        mock_post.return_value = response

        with self.assertRaises(SearchError) as context:
            search_web("where is nottingham")

        self.assertIn("rate limiting", str(context.exception))


    @patch("search.API_KEY", "mock-api-key")
    @patch("search.requests.post")
    def test_http_errors(self, mock_post):

        test_cases = {
            400: "bad request",
            401: "Invalid Tavily API key",
            403: "forbidden access",
            429: "rate limiting",
            500: "server error",
            503: "server error",
            404: "status code 404"
        }

        for status_code, expected_message in test_cases.items():

            with self.subTest(status_code=status_code):
                response = requests.Response()

                response.status_code = status_code

                mock_post.return_value = response

                with self.assertRaises(SearchError) as context:
                    search_web("where is nottingham")

                self.assertIn(expected_message, str(context.exception))

        self.assertEqual(
            mock_post.call_count,
            len(test_cases)
        )


    @patch("search.API_KEY", "mock-api-key")
    @patch("search.requests.post")
    def test_http_error_without_response(self, mock_post):

        mock_post.side_effect = requests.exceptions.HTTPError()

        with self.assertRaises(SearchError) as context:
            search_web("where is nottingham")

        self.assertIn("status code None", str(context.exception))


    @patch("search.API_KEY", "mock-api-key")
    @patch("search.requests.post")
    def test_connection_error(self, mock_post):
        mock_post.side_effect = requests.exceptions.ConnectionError()

        with self.assertRaises(SearchError) as context:
            search_web("where is nottingham")

        self.assertIn("connection error", str(context.exception))


    @patch("search.API_KEY", "mock-api-key")
    @patch("search.requests.post")
    def test_invalid_json(self, mock_post):
        response = requests.Response()
        response.status_code = 200
        response._content = b"Invalid JSON content"

        mock_post.return_value = response

        with self.assertRaises(SearchError) as context:
            search_web("where is nottingham")

        self.assertIn("decode JSON response", str(context.exception))


    @patch("search.API_KEY", None)
    @patch("search.requests.post")
    def test_missing_api_key(self, mock_post):

        with self.assertRaises(ConfigurationError) as context:
            search_web("where is nottingham")

        mock_post.assert_not_called()
    

    @patch("search.API_KEY", "mock-api-key")
    @patch("search.requests.post")
    def test_request_exception(self, mock_post):

        mock_post.side_effect = requests.exceptions.RequestException()

        with self.assertRaises(SearchError) as context:
            search_web("where is nottingham")

        self.assertIn("unexpected error", str(context.exception))


    @patch("search.API_KEY", "mock-api-key")
    @patch("search.requests.post")
    def test_successful_search(self, mock_post):

        mock_data = {
            "results": [
                {
                    "title": "Nottingham",
                    "url": "https://example.com",
                    "content": "Nottingham is a city in England.",
                    "score": 0.95
                }
            ]
        }

        mock_post.return_value.json.return_value = mock_data

        result = search_web("where is nottingham")

        self.assertEqual(result, mock_data)

        mock_post.assert_called_once()



if __name__ == "__main__":
    unittest.main()
