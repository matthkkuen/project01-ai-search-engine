def display_banner():
    print("================================")
    print("  AI SEARCH ENGINE v0.1")
    print("================================")
    pass


def main():
    display_banner()
    print("Type 'exit to quit.")

    while True:
        query = input("Search: ")

        if query.lower() == "exit":
            print("Goodbye!")
            break

        elif query == " " or query is None:
            print("Please enter a valid query.")
            continue
        
        else:
            print(f"Searching for: {query}")



if __name__ == "__main__":
    main()
