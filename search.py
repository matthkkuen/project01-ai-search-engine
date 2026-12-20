import os
import requests
from dotenv import load_dotenv
from pprint import pprint
from exceptions import ConfigurationError, SearchError

load_dotenv()

API_KEY = os.getenv("TAVILY_API_KEY")
API_URL = "https://api.tavily.com/search"


def search_web(query: str) -> dict:
    """Retrieve web search results using the Tavily API."""


    #1: Validate API key
    if not API_KEY:
        raise ConfigurationError("Tavily API key is missing.")

    #2: Create headers dictionary
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    #3: Create payload dictionary
    payload = {
        "query": query,
        "search_depth": "basic",
        "max_results": 5,
        "include_answer": False
    }

    try:
        #4: Send HTTP POST request
        response = requests.post(API_URL, headers=headers, json=payload, timeout=30)

        #5: Validate HTTP response
        response.raise_for_status()  # Raises an HTTPError if the response was unsuccessful

        #6: Return JSON data
        return response.json()

    except requests.exceptions.Timeout as error:
        raise SearchError(
            "Search request timed out. Please try again."
        ) from error


    except requests.exceptions.ConnectionError as error:
        raise SearchError(
            "Search request failed due to a connection error. Please try again."
        ) from error

    except requests.exceptions.HTTPError as error:
        status_code = (
            error.response.status_code
            if error.response is not None
            else None
        )

        if status_code == 400:
            raise SearchError(
                "Search request failed due to a bad request. "
                "Please check your query."
            ) from error

        elif status_code == 401:
            raise SearchError(
                "Invalid Tavily API key."
            ) from error

        elif status_code == 403:
            raise SearchError(
                "Search request failed due to forbidden access. "
                "Please check your API key and permissions."
            ) from error

        elif status_code == 429:
            raise SearchError(
                "Search request failed due to rate limiting. "
                "Please try again later."
            ) from error

        elif status_code is not None and 500 <= status_code < 600:
            raise SearchError(
                "Search request failed due to a server error. "
                "Please try again later."
            ) from error

        else:
            raise SearchError(
                f"Search request failed with status code {status_code}. "
                "Please try again."
            ) from error


    except requests.exceptions.JSONDecodeError as error:
        raise SearchError(
            "Search request failed to decode JSON response. "
            "Please try again."
        ) from error

    except requests.exceptions.RequestException as error:
        # TODO: Handle other request failures
        raise SearchError(
            "Search request failed due to an unexpected error. Please try again."
        ) from error



if __name__ == "__main__":
    result = search_web("Who is Spider-Man?")
    pprint(result)
