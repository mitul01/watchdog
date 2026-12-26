"""
This file contains all the constants used by telegram bot.
"""
import os
from enum import Enum

class Constant(Enum):
    """
    Class to store all the constants for telegram watch bot
    """

    BOT_AUTHORIZATION_TOKEN = os.environ.get('BOT_TOKEN', 'http://localhost:8080/graphql')
    WATCHDOG_GRAPHQL_URL = os.environ.get('WATCHDOG_GRAPHQL_URL', 'http://localhost:8080/graphql')
    BOT_ID = "0025388d-58dd-487e-a033-f832b73ed2df"