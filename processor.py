def extract_results(data: dict) -> list:
    """Extract essential fields from the API response."""

    #1: Get the results list from data
    raw_results = data.get("results", [])
    extracted_results = []

    #4: Extract title, url, content and score
    for item in raw_results:
        result = {
            "title": item.get("title", "Untitled"),
            "url": item.get("url", ""),
            "content": item.get("content", ""),
            "score": item.get("score", 0.0)
        }
        extracted_results.append(result)

    #5: Return the extracted results
    return extracted_results


def rank_results(results: list) -> list:
    """Sort search results by relevance score."""

    # TODO: Sort by score in descending order
    return sorted(results, key=lambda x: x["score"], reverse=True)


def filter_results(results: list, min_score: float = 0.5) -> list:
    """Remove results below the minimum relevance score."""

    #Filter results using the minimum score
    filtered_results = []

    for item in results:
        if item["score"] >= min_score:
            filtered_results.append(item)

    return filtered_results



if __name__ == "__main__":
    mock_data = {
        "results": [
            {
                "title": "Website A",
                "url": "https://example.com/a",
                "content": "Sample content A",
                "score": 0.65
            },
            {
                "title": "Website B",
                "url": "https://example.com/b",
                "content": "Sample content B",
                "score": 0.95
            },
            {
                "title": "Website C",
                "url": "https://example.com/c",
                "content": "Sample content C",
                "score": 0.25
            }
        ]
    }

    extracted = extract_results(mock_data)
    ranked = rank_results(extracted)
    filtered = filter_results(ranked)

    for result in filtered:
        print(result["title"], result["score"])