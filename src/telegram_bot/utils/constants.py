"""
This file contains all the constants used by telegram bot.
"""


class Constant:
    """Class to store all the constants for telegram watch bot."""
    _BOT_AUTHORIZATION_TOKEN = "6419658134:AAH2StKZINMJE5K2poiWZlA0yvIL1nh2TOE"
    _WATCHDOG_GRAPHQL_URL = "http://localhost:8080/graphql"
    _BOT_ID = "0025388d-58dd-487e-a033-f832b73ed2df"

    @property
    def BOT_AUTHORIZATION_TOKEN(self) -> str:
        """
        Getter for BOT_AUTHORIZATION_TOKEN property

        Returns:
            str: BOT_AUTHORIZATION_TOKEN
        """
        return self._BOT_AUTHORIZATION_TOKEN

    @property
    def WATCHDOG_GRAPHQL_URL(self) -> str:
        """
        Getter for WATCHDOG_GRAPHQL_URL property

        Returns:
            str: WATCHDOG_GRAPHQL_URL
        """
        return self._WATCHDOG_GRAPHQL_URL

    @property
    def BOT_ID(self) -> str:
        """
        Getter for BOT_ID property

        Returns:
            str: BOT_ID
        """
        return self._BOT_ID
