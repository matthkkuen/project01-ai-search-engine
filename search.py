import os
import requests
from dotenv import load_dotenv
from pprint import pprint

load_dotenv()

API_KEY = os.getenv("TAVILY_API_KEY")
API_URL = "https://api.tavily.com/search"


def search_web(query: str) -> dict:
    """Retrieve web search results using the Tavily API."""


    #1: Validate API key
    if not API_KEY:
        raise ValueError("API key is missing.")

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

    #4: Send HTTP POST request
    response = requests.post(API_URL, headers=headers, json=payload, timeout=30)

    #5: Validate HTTP response
    response.raise_for_status()  # Raises an HTTPError if the response was unsuccessful

    #6: Return JSON data
    return response.json()


if __name__ == "__main__":
    result = search_web("Who is Spider-Man?")
    pprint(result)
