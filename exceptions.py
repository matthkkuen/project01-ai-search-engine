class SearchEngineError(Exception):
    """Base exception for the AI Search Engine."""
    pass


class ConfigurationError(SearchEngineError):
    """Raised when application configuration is invalid."""
    pass


class SearchError(SearchEngineError):
    """Raised when web search fails."""
    pass

class LLMError(SearchEngineError):
    """Raised when AI answer generation fails."""
    pass