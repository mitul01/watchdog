"""
Conversation.py depicts the conversation between the bot and user for tracking the expenses.
For every user action different handlers are defined for interacting with the user.
"""
import typer
from pyfiglet import Figlet
from telegram.ext import Application
from telegram import Update
from telegram_bot.handlers.user_registration import UserHandlers
from telegram_bot.handlers.account import AccountHandlers
from telegram_bot.handlers.expense import ExpenseHandlers
from telegram_bot.handlers.helpers import HelperHandlers
from telegram_bot.utils.constants import Constant
from core.logger import Logger


def main() -> None:
    """
    Main function to initialize the telegram bot and register all the handlers.
    """
    logger: Logger = Logger.logger().getLogger('Initializing application')
    try:
        logger.info(
            "[bold green italic]Initializing [/bold green italic]"
            "[bold italic red]Telegram-watchdog bot[/bold italic "
            "red]...",
            extra={"markup": True}
        )
        # Create Application with Bot Token
        logger.info(Constant.BOT_AUTHORIZATION_TOKEN.value)
        application = Application.builder().token(
            Constant.BOT_AUTHORIZATION_TOKEN.value).build()
        logger.info("[bold italic green]Registering Handlers..."
                    "[/bold italic green]", extra={"markup": True})

        # Register user interaction handlers
        application.add_handler(UserHandlers.greetings())
        application.add_handler(UserHandlers.login())
        application.add_handler(UserHandlers.cancel())
        application.add_handler(UserHandlers.logout())
        application.add_handler(AccountHandlers.get_account())
        application.add_handler(AccountHandlers.new_account())
        application.add_handler(AccountHandlers.switch_account())
        application.add_handler(AccountHandlers.list_accounts())
        application.add_handler(AccountHandlers.delete_account())
        application.add_handler(ExpenseHandlers.update_expense())
        application.add_handler(ExpenseHandlers.expense_summary())
        application.add_handler(HelperHandlers.yes_or_no())
        application.add_handler(HelperHandlers.help())
        logger.info("[bold italic green]Registered handlers"
                    "successfully.[/bold italic green]", extra={"markup": True})

        # Poll the bot for capturing the updates
        application.run_polling(allowed_updates=Update.ALL_TYPES)
    except Exception as e:
        logger.error("Unable to start application due to: %s", str(e))


if __name__ == "__main__":
    print(r"==========================================================================================================")
    figlet = Figlet(font='slant')
    print(figlet.renderText('WATCHDOG'), end="")
    print(r"_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _")
    typer.run(main)
