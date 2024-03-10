"""
Conversation.py depicts the conversation between the bot and user for tracking the expenses. For every user
action different handlers are defined for interacting with the user.
"""

from telegram.ext import Application
from telegram import Update
from expenses.expense import Expense
from user_registration.user_registration import UserRegistration
from commons.constants import Constant


def main() -> None:
    """
    Main function to initialize the telegram bot.
    """
    # Create Application with Bot Token
    application = Application.builder().token(Constant.BOT_AUTHORIZATION_TOKEN).build()

    # Register user interaction handlers
    application.add_handler(UserRegistration.bot_greeting_handler())
    application.add_handler(UserRegistration.user_registration_handler())
    application.add_handler(UserRegistration.cancel_handler())
    application.add_handler(Expense.add_expense_handler())
    application.add_handler(Expense.delete_expense_handler())
    application.add_handler(Expense.update_expense_handler())

    # Poll the bot for capturing the updates
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
