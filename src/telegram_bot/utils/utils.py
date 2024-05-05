"""
Collection of utility functions used by telegram bot
"""

from typing import Any

class Utils:
    """
    Contains all the common methods used across telegram bot.
    """
    @classmethod
    def get_input_from_user(cls, text_message: str) -> list:
        """
        function to get the text message from command.
        """
        return text_message.split()[1:]

    @classmethod
    def extract_data_from_resp(cls, resp: dict, querying: str) -> Any:
        """
        function to get data from json response.
        """
        return resp["data"][querying]
