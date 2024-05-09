"""
Custom Exceptions used across all watchdog bots
"""

class GraphQLQueryException(Exception):
    """
    GraphQL Query custom exception
    """

    def __init__(self, status_code: int, query: object) -> None:
        """
        Constructor for GraphQLQueryException

        Args:
            status_code (int): Status Code of the graphql request
            query (object): Graphql query
        """
        self.message = f"Query failed to run by returning code of {status_code}. {query}"
        super().__init__(self.message)

class InternalServerErrorException(Exception):
    """
    Internal server error custom exception
    """

    def __init__(self, error: str) -> None:
        """
        Constructor for InternalServerErrorException

        Args:
            error (str): Custom error message
        """
        self.message = f"Internal Server Error - {error}"
        super().__init__(self.message)

class UsernameAlreadyExistsException(Exception):
    """
    Username already exists custom exception
    """
    def __init__(self, error: str) -> None:
        """
        Constructor for UsernameAlreadyExistsException

        Args:
            error (str): Custom error message
        """
        self.message = f"Username already exists - {error}"
        super().__init__(self.message)

class NoChatContextExistsException(Exception):
    """
    No chat context exists custom exception
    """
    def __init__(self, error: str) -> None:
        """
        Constructor for NoChatContextExistsException

        Args:
            error (str): Custom error message
        """
        self.message = error
        super().__init__(self.message)

class NoAccountExistsException(Exception):
    """
    No account exists custom exception
    """
    def __init__(self, error: str) -> None:
        """
        Constructor for NoAccountExistsException

        Args:
            error (str): Custom error message
        """
        self.message = error
        super().__init__(self.message)
