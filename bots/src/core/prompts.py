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
        • `/a`: Get details of current account
        • `/la`: List accounts
        • `/na`: Create new account
            *Usage:* `na <account_name\>`
        • `/sa`: Switch account
            *Usage:* `sa <account_name\>`
        • `/da`: Delete account
            *Usage:* `da <account_name\>`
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

    USER_SELECTED_ACCOUNT = r'''
    Current selected account \- *{0}*
    '''

    USER_CREATION_CONFIRMATION = r'''
    No such user exists\. Do you want to create a new user\? \- *{0}*
    '''

    USER_SUCCESSFULLY_REGISTERED = r'''
    Hurray\! Welcome *{0}* to the watchdog community\. \
    Watchdog will help you manage your expenses without leaving your favourite messaging app\. \
    To get started, we have created a default account \- *{1}* and set as the current account\. \
    ''' + INSTRUCTION_MANUAL

    NEW_ACCOUNT_CREATED = r'''
    New account \- *{0}* was successfully created\. \
    To switch to this account run \
    `/sa {0}`
    '''

    ACCOUNT_DOES_NOT_EXIST = r'''
    Account *{0}* does not exist for the currently logged in user *{1}*\. \
    Use \- `/la` to list available accounts\.
    '''

    CANNOT_DELETE_CURRENT_ACCOUNT = r'''
    Account *{0}* is set as current account\. To delete this account switch to another account using \
    `/sa <acc-name>`
    '''

    ACCOUNT_DELETE_CONFIRMATION = r'''
    Do you really want to delete this account \- *{0}* \?
    '''

    ACCOUNT_DELETED = r'''
    Account was successfully deleted\.
    '''

    LIST_ACCOUNTS = r'''
    List of accounts for user *{0}* \- \
    {1}
    '''

    USERNAME_TAKEN = r'''
    Username is already taken\. Please try again with some other username\.
    '''

    EXPENSE_ADDED = r'''
    Expense *{0}* of amount *{1}* was added to the account *{2}*
    '''

    EXPENSE_SUMMARY = r'''
    TOTAL EXPENSES \- *{0}*\
    \
    Account split \-\
    {1}
    '''

    NO_CONTEXT_FOUND = r'''
    No user is mapped to the current chat context\. \
    To login with new user, respond with\: \
    `/watchdog <username>`\.
    '''

    CANCEL_MESSAGE = r'''
    Bye👋\! I hope we can talk again some day\.
    '''

    SKIP_MESSAGE = r'''
    Skipping \.\.\.
    '''

    LOGOUT_MESSAGE = r'''
    Bye👋\! I hope we can talk again some day\.
    '''

    ERROR_MESSAGE = r'''
    We are facing some issues\. Please try back after sometime\.
    '''

    WRONG_COMMAND_ENTERED = r'''
    Oops\! Looks like you entered a wrong command\. Try again with \- \
    {0}
    '''
