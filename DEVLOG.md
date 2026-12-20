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

## Milestone 06 — Source Citations

### Implementation
- Created a dedicated `citations.py` module.
- Implemented regular expression-based citation extraction.
- Removed duplicate citations while preserving their original order.
- Implemented citation number validation.
- Mapped valid citation numbers to their corresponding search results.
- Improved prompt instructions to encourage consistent inline citations.
- Added warnings for missing and invalid citations.
- Implemented a fallback mechanism to display retrieved sources when no valid citations are available.
- Integrated citation processing into the CLI.
- Updated the application version to v0.4.

### Challenges & Solutions

**Incorrect citation mapping**

Citation numbers start at 1, while Python list indices start at 0.

Solution: Used `citation - 1` to access the corresponding search result.

**Duplicate citations**

AI-generated answers may reference the same source multiple times.

Solution: Used `dict.fromkeys()` to remove duplicate citations while preserving their first occurrence order.

**Conflicting information**

Different web sources may provide inconsistent information.

Solution: Updated prompt instructions to encourage the model to explain disagreements and cite the respective sources.

### Successful End-to-End Test
- Query: "where is nottingham"
- Unique citations: 5
- Valid references: 5
- Invalid references: 0
- Citation number validity: 100%
- Source mapping: Successful

### Lessons Learned
- Regular expressions and pattern matching
- Data validation
- Order-preserving deduplication
- List indexing and off-by-one errors
- Source attribution
- Citation hallucination detection
- Prompt engineering
- Fallback mechanisms

### Current Limitations
- Citation validation checks reference numbers rather than factual accuracy.
- Source credibility is not independently assessed.
- Unsupported citation formats may not be detected.
- API exceptions are not fully handled.
- Markdown formatting is displayed as plain text.

### Next Step
Implement robust exception handling and improve application reliability.

---

## Milestone 07 — Error Handling

### Implementation
- Implemented custom application exceptions.
- Added Tavily and Gemini API error handling.
- Handled network failures, timeouts, authentication errors, rate limits and server errors.
- Implemented exception chaining.
- Added automated unit tests using `unittest` and `unittest.mock`.
- Implemented parameterised testing and regression testing.
- Added graceful CLI termination using `KeyboardInterrupt` and `EOFError`.
- Implemented graceful degradation to preserve search results when AI generation fails.
- Updated the application version to v0.5.

### Lessons Learned
- Exception handling and inheritance
- Exception chaining
- HTTP status codes
- Mocking and automated unit testing
- Parameterised testing
- Regression testing
- Graceful degradation
- Application reliability

### Current Limitations
- Automatic retries are not implemented.
- API response schema validation remains limited.
- Citation validation does not verify factual accuracy.

### Next Step
Complete project documentation and prepare the final release.

---

## Milestone 08 — Documentation and Final Release

### Implementation
- Completed the project README.
- Documented the application architecture and technology stack.
- Added installation and configuration instructions.
- Documented application usage, error handling and testing.
- Recorded current limitations and potential future improvements.
- Updated the application version to v1.0.0.
- Prepared the first official project release.

### Final Project Results
- Completed all eight development phases.
- Implemented a modular Retrieval-Augmented Generation pipeline.
- Integrated Tavily and Google Gemini APIs.
- Implemented citation extraction, validation and source attribution.
- Implemented custom exceptions and graceful degradation.
- Achieved 13 passing automated unit tests.
- Successfully demonstrated live end-to-end AI search.

### Lessons Learned
- End-to-end AI application development
- Software architecture and modular design
- API integration and prompt engineering
- Data validation and error handling
- Automated testing
- GitHub Flow
- Technical documentation
- Software versioning and release management

### Final Status
Project 01 is complete.

Version: v1.0.0

Future improvements may be implemented separately from the original project scope.

---