"""
This file contains all the bot prompts used while interacting with the user
for tracking the expenses.
"""

from enum import Enum

class BotPrompt(Enum):
    """
    Bot Class contains all the Bot Prompts.
    """
    BOT_GREETINGS = r'''
     *Howdy there\!\!\!* 👋 \
    I am *Watch Dog* , your personal expense tracker bot \
    Would you like to introduce yourself to me? \
    If yes, respond with:  `/watchdog <username>` \
    or else type `/cancel` to skip
    '''

    INSTRUCTION_MANUAL = r'''
    *For start tracking your expenses\. Please follow the below instruction carefully:* \
    *1\. Accounts:*
        • `/ca`: Get details of current account
        • `/la`: List accounts
        • `/sa`: Switch account
            *Usage:* `sa <account_name\>`
    *2\. Expenses:*
        • `/e`: Add expense in the current account
            *Usage:* `/e <expense_name\> <amount\>`
        • `/es`: Expense Summary
    '''

    USER_ALREADY_REGISTERED = r'''
    Voila *{0}*\! Hope your day is going well and your monthly expenses are under control\. \
    
    Current Account \- *{1}*
    ''' + INSTRUCTION_MANUAL

    USER_CONTEXT_PRESENT = r'''
    *{0}* user is already mapped with the present chat window\. \
    Run \- `/logout` command first if you want to login with different user\.
    '''

    USER_SUCCESSFULLY_REGISTERED = r'''
    Hurray\! Welcome *{0}* to the watchdog community\. \
    Watchdog will help you manage your expenses without leaving your favourite messaging app\. \
    To get started, we have created a default account \- *{1}* and set as the current account\. \
    ''' + INSTRUCTION_MANUAL

    USERNAME_TAKEN = r'''
    Username is already taken\. Please try again with some other username\.
    '''

    NO_CONTEXT_FOUND = r'''
    No user is mapped to the current chat context\. \
    To login with new user, respond with\: \
    `/watchdog <username>`\.
    '''

    CANCEL_MESSAGE = r'''
    Bye👋\! I hope we can talk again some day\.
    '''

    LOGOUT_MESSAGE = r'''
    Bye👋\! I hope we can talk again some day\.
    '''

    ERROR_MESSAGE = r'''
    We are facing some issues\. Please try back after sometime\.
    '''
