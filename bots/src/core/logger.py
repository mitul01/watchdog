"""
Comon core logging implementation to print uniform logs across all watchdog bots
"""

import logging
from rich.logging import RichHandler


class Logger:
    """
    Comon core logging implementation to print uniform logs across all watchdog bots
    """

    @classmethod
    def logger(cls):
        """
        function to get logger.
        """
        logging.basicConfig(
            format="%(name)s - %(message)s", level=logging.INFO, handlers=[RichHandler()]
        )
        logging.getLogger("httpx").setLevel(logging.WARNING)
        return logging
