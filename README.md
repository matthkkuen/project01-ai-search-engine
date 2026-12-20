# Project01 - AI Search Engine

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3-blue)
![Tests](https://img.shields.io/badge/tests-13%20passed-brightgreen)
![Status](https://img.shields.io/badge/status-completed-success)

A Python-based AI search engine inspired by Perplexity AI, combining real-time web retrieval with large language model generation through Retrieval-Augmented Generation (RAG).

This project was developed as part of a personal computer science holiday project series to explore AI engineering, API integration and software engineering practices.

## Features

- Interactive command-line interface.
- Real-time web search using the Tavily API.
- Search result extraction, ranking and relevance filtering.
- AI-powered answer generation using Google Gemini.
- Retrieval-Augmented Generation (RAG).
- Inline source citations and reference validation.
- Order-preserving citation deduplication.
- Missing and invalid citation warnings.
- Custom application exceptions.
- Graceful degradation when AI generation fails.
- Automated unit testing with mock API responses.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tavily API | Web search and information retrieval |
| Google Gemini API | AI answer generation |
| Requests | HTTP requests |
| Google Gen AI SDK | LLM API integration |
| Python-dotenv | Environment variable management |
| Regular Expressions | Citation extraction |
| unittest | Automated testing |
| unittest.mock | API mocking |
| Git & GitHub | Version control and development workflow |

## Architecture

```mermaid
flowchart TD
    A[User Query] --> B[Tavily Search API]
    B --> C[Extract Search Results]
    C --> D[Rank and Filter Results]
    D --> E[Build Context and Prompt]
    E --> F[Google Gemini API]
    F --> G[Extract Citations]
    G --> H[Validate References]
    H --> I[Display Answer and Cited Sources]
    F -->|Generation Failure| J[Display Retrieved Sources]
    B -->|Search Failure| K[Display Error Message]
```

The application follows a modular architecture in which each Python module has a separate responsibility.

## Project Structure

```text
project01-ai-search-engine/
├── main.py
├── search.py
├── processor.py
├── llm.py
├── citations.py
├── exceptions.py
├── test_search.py
├── test_llm.py
├── requirements.txt
├── .env.example
├── .gitignore
├── DEVLOG.md
├── README.md
└── LICENSE
```

| Module | Responsibility |
|---|---|
| main.py | CLI and application orchestration |
| search.py | Web retrieval and search API integration |
| processor.py | Result extraction, ranking and filtering |
| llm.py | Context construction and AI generation |
| citations.py | Citation extraction and validation |
| exceptions.py | Custom application exceptions |
| test_search.py | Search API unit tests |
| test_llm.py | LLM unit tests |

## Installation

### Prerequisites

- Python 3
- Git
- A Tavily API key
- A Google Gemini API key

### 1. Clone the repository

Clone this repository using the URL provided by GitHub, then enter the project directory.

```bash
cd project01-ai-search-engine
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local environment file:

```bash
cp .env.example .env
```

Add your API keys to `.env`:

```env
TAVILY_API_KEY=your_tavily_api_key
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your actual API keys to GitHub.

## Usage

Run the application:

```bash
python main.py
```

Enter a search query when prompted.

Example:

```text
================================
  AI SEARCH ENGINE v1.0.0
================================
Type 'exit' or 'quit' to quit.

Search: where is nottingham

Searching for: where is nottingham
Generating AI answer...

AI ANSWER:
Nottingham is a city located in the East Midlands
of England [1][2].

Citation check: 2 valid, 0 invalid references.

CITED SOURCES:
[1] Source title
    Source URL
[2] Source title
    Source URL

Search: quit
Goodbye!
```

The example is illustrative. Actual answers and sources vary depending on retrieved information and model output.

## Error Handling

The application handles common failures, including:

- Missing API keys.
- Authentication and permission errors.
- Network connection failures.
- Request timeouts.
- API rate limits.
- Server errors.
- Invalid JSON responses from the search API.
- Empty AI-generated responses.
- Keyboard interruption and end-of-file input.

If AI generation fails after a successful web search, the application is designed to display retrieved sources instead of terminating.

## Testing

Run the automated test suite:

```bash
python -m unittest discover -v
```

Latest recorded test results:

| Test suite | Passed |
|---|---:|
| Search API | 9/9 |
| LLM | 4/4 |
| Total | 13/13 |

Automated tests use mocked API responses and do not consume external API credits.

## Development Roadmap

- [x] Phase 1 — Environment and Repository Setup
- [x] Phase 2 — CLI Implementation
- [x] Phase 3 — Search API Integration
- [x] Phase 4 — Data Processing
- [x] Phase 5 — LLM Integration
- [x] Phase 6 — Source Citations
- [x] Phase 7 — Error Handling
- [x] Phase 8 — Documentation and Final Release

Detailed development milestones, technical challenges and lessons learned are documented in [DEVLOG.md](DEVLOG.md).

## Current Limitations

- Search result quality depends on external web sources.
- Citation validation confirms reference numbers rather than factual accuracy.
- Source credibility is not independently assessed.
- Unsupported citation formats may not be detected.
- API usage is subject to provider quotas and rate limits.
- Automatic retries and caching are not implemented.
- Markdown formatting is displayed as plain text.
- The application currently uses a command-line interface.

## Potential Future Improvements

- Web-based user interface.
- Streaming AI responses.
- Conversation history and follow-up questions.
- Search result caching.
- Source credibility assessment.
- Semantic search and vector databases.
- Improved citation verification.
- Asynchronous API requests.
- Expanded automated test coverage.

## Learning Outcomes

This project provided practical experience in:

- Retrieval-Augmented Generation.
- Prompt engineering.
- REST API integration.
- Modular software architecture.
- Data processing and validation.
- Regular expressions.
- Exception handling and graceful degradation.
- Automated unit testing and mocking.
- Git branching and pull request workflows.
- Technical documentation and software releases.

## License

See the [LICENSE](LICENSE) file for details.

---

Project 01 — Computer Science Holiday Projects.