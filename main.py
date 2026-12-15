from search import search_web

def display_banner():
    print("================================")
    print("  AI SEARCH ENGINE v0.1")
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
            print("Results:", results)



if __name__ == "__main__":
    main()
