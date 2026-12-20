from search import search_web
from processor import extract_results, rank_results, filter_results
from llm import generate_answer
from citations import extract_citations, validate_citations, get_cited_sources
from exceptions import ConfigurationError, LLMError, SearchError

def display_banner():
    print("================================")
    print("  AI SEARCH ENGINE v1.0.0")
    print("================================")


def main():
    display_banner()
    print("Type 'exit' or 'quit' to quit.")

    try:
        while True:
            query = input("Search: ").strip()

            if query.lower() in ("exit", "quit"):
                print("Goodbye!")
                break

            if not query:
                print("Please enter a valid query.")
                continue

            print(f"Searching for: {query}")

            # Search and data processing
            try:
                results = search_web(query)

            except (SearchError, ConfigurationError) as error:
                print(f"Error: {error}\n")
                continue

            extracted = extract_results(results)
            ranked = rank_results(extracted)
            filtered = filter_results(ranked)

            if not filtered:
                print("No relevant results found.")
                continue

            # AI generation
            try:
                print("\nGenerating AI answer...")
                answer = generate_answer(query, filtered)

            except (LLMError, ConfigurationError) as error:
                print(f"\nWarning: {error}")
                print("Displaying search results instead.")

                print("\nRETRIEVED SOURCES:")

                for index, result in enumerate(filtered, start=1):
                    print(f"[{index}] {result['title']}")
                    print(f"    {result['url']}")

                print()
                continue

            # Display answer
            print("\nAI ANSWER:")
            print(answer)

            # Citation processing
            citations = extract_citations(answer)
            valid, invalid = validate_citations(citations, filtered)
            sources = get_cited_sources(valid, filtered)

            print(f"\nCitation check: {len(valid)} valid, "
                  f"{len(invalid)} invalid references.")

            if not citations:
                print("Warning: No citations found in the AI answer.")

            if invalid:
                print(f"Warning: Invalid citation references: {invalid}")

            if sources:
                print("\nCITED SOURCES:")

                for source in sources:
                    print(f"[{source['citation']}] {source['title']}")
                    print(f"    {source['url']}")

            else:
                print("\nRETRIEVED SOURCES (UNCITED):")

                for index, result in enumerate(filtered, start=1):
                    print(f"[{index}] {result['title']}")
                    print(f"    {result['url']}")

            print()

    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
