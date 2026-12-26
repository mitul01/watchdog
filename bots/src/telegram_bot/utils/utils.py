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

    @classmethod
    def sum_expenses_by_account(cls, expenses: dict):
        """
        function to get sum of expenses per account
        """
        expenses_per_account = {}
        total = 0
        for exp in expenses:
            if exp["account"]["name"] not in expenses_per_account.keys():
                expenses_per_account[exp["account"]["name"]] = 0

            expenses_per_account[exp["account"]["name"]] += exp["amount"]
            total += exp["amount"]

        return total,expenses_per_account
