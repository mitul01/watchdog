"""
This file contains all the bot prompts used while interacting with the user
for tracking the expenses.
"""


class BotPrompt:
    """
    Bot Class contains all the Bot Prompts.
    """
    BOT_GREETINGS = r'''
    👋 *Howdy There \!\!\!* \n
    I am *Watch Dog* 🐶, your personal expense tracker bot \. Would you like to introduce yourself to me? 
    If yes, respond with First Name, Last Name & Phone Number in this format:
    `/watchdog <firstname> <lastname> <phone_no>`
    or else type `/cancel` to skip\.
    '''

    INSTRUCTION_MANUAL = r'''
    *For start tracking your expenses\. Please follow the below instruction carefully:*
    *1\. Accounts:*
        \* `ga: details of current account`
    *2\. Expenses:*
        • `ge: get expenses in the current account`
        • `ae: add expense`
            *Usage:* `ae <exp_name\> <amount\>`
        • `ue: update expense`
            *Usage:* `ue <exp_id\> <exp_name\> <amount\>`
        • `de: delete expense`
            *Usage:* `de <exp_id\>`
    '''

    USER_ALREADY_REGISTERED = r'''
    `User {0} {1} with phone number\({2}\) is already registered\.`
    '''

    USER_SUCCESSFULLY_REGISTERED = r'''
    `User {0} {1} with phone number\({2}\) successfully registered\.`
    '''

    CANCEL_MESSAGE = r'''
    Bye👋\! I hope we can talk again some day\.
    '''