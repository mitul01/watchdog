"""
Serves as the entrypoint for our telegram watch dog bot.
"""
import telegram
from telegram import Update, ReplyKeyboardRemove
from telegram.ext import CommandHandler, ContextTypes
from commons.bot_prompts import BotPrompt
from commons.utils import Utils


class UserRegistration:
    @classmethod
    async def bot_greetings(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Start the conversation with user and ask them to register if not registered.
        Else display the instruction manual.
        """

        # TODO Check if the user is registered
        user_exists = False
        if user_exists:
            await update.message.reply_text(
                BotPrompt.INSTRUCTION_MANUAL, parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )
        else:
            await update.message.reply_text(
                BotPrompt.BOT_GREETINGS, parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )

    @classmethod
    async def user_registration(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Stores the user's details and prompts instruction to save the expenses"""

        # TODO Check if the user is registered if not add the user
        user_exists = False
        input_msg = Utils.get_input_from_user(update.message.text)
        first_name, last_name, phone_no = input_msg

        if user_exists:
            await update.message.reply_text(
                BotPrompt.USER_ALREADY_REGISTERED.format(first_name, last_name, phone_no)+BotPrompt.INSTRUCTION_MANUAL,
                parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )
        else:
            # TODO Add user to the database
            await update.message.reply_text(
                BotPrompt.USER_SUCCESSFULLY_REGISTERED.format(first_name, last_name, phone_no)+BotPrompt.INSTRUCTION_MANUAL,
                parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )

    @classmethod
    async def cancel(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Cancels and ends the conversation."""
        user = update.message.from_user
        await update.message.reply_text(
            BotPrompt.CANCEL_MESSAGE, reply_markup=ReplyKeyboardRemove()
        )

    @classmethod
    def bot_greeting_handler(cls):
        return CommandHandler("hi", cls.bot_greetings)

    @classmethod
    def user_registration_handler(cls):
        return CommandHandler("watchdog", cls.user_registration)

    @classmethod
    def cancel_handler(cls):
        return CommandHandler("cancel", cls.cancel)
