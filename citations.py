import re


def extract_citations(answer: str) -> list[int]:
    """Extract unique citation numbers from an AI answer."""

    matches = re.findall(r"\[(\d+)\]", answer)

    numbers = [int(match) for match in matches]

    unique = list(dict.fromkeys(numbers))

    return unique


def validate_citations(
    citations: list[int], results: list
) -> tuple[list, list]:
    """Separate valid and invalid citation numbers."""

    valid = []
    invalid = []

    for citation in citations:
        if 1 <= citation <= len(results):
            valid.append(citation)
        else:
            invalid.append(citation)

    return valid, invalid


def get_cited_sources(
    citations: list[int], results: list
) -> list[dict]:
    """Map valid citation numbers to their original sources."""

    cited_sources = []

    for citation in citations:
        source = results[citation - 1]

        reference = {
            "citation": citation,
            "title": source["title"],
            "url": source["url"]
        }
        
        cited_sources.append(reference)

    return cited_sources



if __name__ == "__main__":
    mock_results = [
        {
            "title": "Wikipedia",
            "url": "https://en.wikipedia.org/wiki/Nottingham"
        },
        {
            "title": "GetTheData",
            "url": "https://getthedata.com/nottingham/where-is-nottingham"
        },
        {
            "title": "Definitions.net",
            "url": "https://www.definitions.net/definition/Nottingham"
        }
    ]

    answer = (
        "Nottingham is a city in England [1]. "
        "It is located in the East Midlands [2]. "
        "It has historical associations [1][3]. "
        "Additional information [8]."
    )

    citations = extract_citations(answer)
    valid, invalid = validate_citations(citations, mock_results)
    sources = get_cited_sources(valid, mock_results)

    print("Extracted citations:", citations)
    print("Valid citations:", valid)
    print("Invalid citations:", invalid)

    print("\nCITED SOURCES:")

    for source in sources:
        print(f"[{source['citation']}] {source['title']}")
        print(f"    {source['url']}")