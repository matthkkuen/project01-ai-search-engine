from search import search_web
from processor import extract_results, rank_results, filter_results

def display_banner():
    print("================================")
    print("  AI SEARCH ENGINE v0.2")
    print("================================")


def main():
    display_banner()
    print("Type 'exit' to quit.")

    while True:
        query = input("Search: ").strip()

        if query.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        elif not query:
            print("Please enter a valid query.")
            continue
        
        else:
            print(f"Searching for: {query}")

            results = search_web(query)
            extracted = extract_results(results)
            ranked = rank_results(extracted)
            filtered = filter_results(ranked)

            if not filtered:
                print("No relevant results found.")
                continue

            response_time = results.get("response_time", 0)
            print(f"\nFound {len(filtered)} results in {response_time:.2f} seconds:")

            for index, result in enumerate(filtered, start=1):
                print(f"\n{index}. {result['title']}")
                print(f"   URL: {result['url']}")
                print(f"   Relevance Score: {result['score']:.4f}")
                
            print()


if __name__ == "__main__":
    main()
