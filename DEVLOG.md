# Development Log — AI Search Engine

## Milestone 01 — Environment & Repository Setup

### Implementation
- Created a public GitHub repository.
- Configured the local development environment on macOS.
- Set up a Python virtual environment.
- Initialised the project file structure.
- Configured `.gitignore` to exclude sensitive files and local dependencies.
- Established version control using Git and GitHub.

### Lessons Learned
- Python virtual environments
- Dependency isolation
- Git repository management
- Basic Git commands
- Project structure and organisation

### Next Step
Implement the command-line interface.

---

## Milestone 02 — CLI Implementation

### Implementation
- Created an application banner.
- Implemented a continuous search input loop.
- Added case-insensitive exit commands.
- Implemented empty and whitespace input validation.
- Preserved the original search query formatting.
- Used a feature branch and pull request workflow.

### Challenges & Solutions

**Empty input validation**

The initial implementation only checked for a single space and `None`, which failed to detect empty strings and multiple whitespace characters.

Solution: Used `.strip()` and `not query` to handle empty and whitespace-only inputs.

**Query formatting**

Using `.title()` modified the original capitalisation of search queries.

Solution: Preserved the original query to maintain consistency with user input.

### Lessons Learned
- Python string manipulation
- Conditional statements and loops
- Input validation
- Modular programming
- Edge case handling
- Git branching and pull requests
- Code review and iterative development

### Next Step
Integrate the Tavily Search API to retrieve real-world web search results.

---

## Milestone 03 — Search API Integration

### Implementation
- Integrated Tavily Search API using HTTP POST requests.
- Implemented API key authentication using environment variables.
- Connected the search module to the CLI.
- Successfully retrieved real-world web search results.

### First Successful Search
- Query: "where is nottingham"
- Results retrieved: 5
- API response time: 0.67 seconds
- Highest relevance score: 0.83682144

### Lessons Learned
- REST API integration
- HTTP headers and authentication
- JSON deserialization
- Nested dictionaries and lists
- Modular programming

### Current Limitations
- Search results are displayed as raw dictionaries.
- No result filtering or custom ranking.
- No LLM-generated answers.
- Limited exception handling.

### Next Step
Implement structured search result processing and formatting.

---

## Milestone 04 — Data Processing

### Implementation
- Created a dedicated `processor.py` module.
- Extracted essential fields from raw API responses.
- Implemented descending relevance-based ranking.
- Added configurable minimum relevance score filtering.
- Integrated the data processing pipeline with the CLI.
- Improved terminal output with numbered results, URLs and formatted relevance scores.
- Added empty search result handling.

### Challenges & Solutions

**Separation of responsibilities**

The initial extraction function also performed result sorting.

Solution: Separated extraction, ranking and filtering into independent functions to improve modularity and testability.

**Raw search result presentation**

Displaying raw Python dictionaries made search results difficult to read.

Solution: Used formatted strings and enumeration to present structured, readable search results.

### Lessons Learned
- Nested dictionaries and lists
- Dictionary `.get()` method
- Lambda functions
- Sorting and filtering
- Algorithm time and space complexity
- Mock data testing
- Python string formatting
- Separation of concerns

### Current Limitations
- Relevance filtering uses a fixed default threshold.
- Relevance scores do not measure source reliability.
- No LLM-generated answers.
- Limited exception handling.

### Next Step
Integrate the Gemini API to generate contextual answers using processed web search results.

---

## Milestone 05 — LLM Integration

### Implementation
- Integrated the Google Gemini API using the official Python SDK.
- Configured secure Gemini API key management.
- Implemented `build_context()` to convert processed search results into textual context.
- Implemented `build_prompt()` to construct grounded prompts using retrieved information.
- Implemented `generate_answer()` to generate AI-powered responses.
- Added early return handling for empty search results.
- Integrated the LLM module with the existing search and data processing pipeline.
- Successfully implemented a basic Retrieval-Augmented Generation (RAG) architecture.

### Challenges & Solutions

**Incorrect loop indentation**

The initial context construction function only retained the final search result.

Solution: Moved the append operation inside the loop to preserve all retrieved sources.

**Variable scope**

The answer generation function attempted to access a prompt variable defined inside another function.

Solution: Used function return values to explicitly pass context and prompt data between functions.

**Unreachable code**

Empty result validation was initially placed after a return statement in the prompt construction function.

Solution: Moved the validation into the answer generation function as a guard clause.

### First Successful End-to-End RAG Search

- Query: "where is nottingham"
- Retrieved sources: 5
- Search API response time: 0.64 seconds
- Highest relevance score: 0.8344
- AI answer generation: Successful

### Lessons Learned
- Retrieval-Augmented Generation (RAG)
- Prompt engineering
- Context augmentation
- LLM API integration
- Python SDK usage
- Variable scope and indentation
- Guard clauses and early returns
- End-to-end integration testing

### Current Limitations
- Inline citations are not consistently generated or validated.
- Search sources may contain conflicting information.
- Source credibility is not independently assessed.
- Markdown formatting is displayed as plain text.
- Total processing time is not measured.
- Limited exception handling.

### Next Step
Implement consistent inline citations and source reference validation.

---