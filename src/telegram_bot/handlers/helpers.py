"""
Implementation of helper commands for telegram bot
"""
import telegram
from telegram import Update
from telegram.ext import ContextTypes, CallbackQueryHandler, CommandHandler
from core.prompts import BotPrompt
from core.graphql import GraphQLService
from core.commands import WatchDogBotCommandPallete, HelperCommands
from core.logger import Logger
from telegram_bot.utils.constants import Constant
from telegram_bot.handlers.user_registration import UserRegistration

logger: Logger = Logger.logger().getLogger('UserRegistration')


class Helpers:
    """
    Class Helpers contains command handlers implementation for utility/add-on commands.
    """
    graphql_service = GraphQLService()

    @classmethod
    async def yes_or_no(cls, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """
        Parses the Yes/No CallbackQuery and performes post action for different commands
        """
        query = update.callback_query
        await query.answer()

        query_res = query.data.split("_")
        is_yes = query_res[0] == "yes"
        command = query_res[1]

        if is_yes:
            if command == "da":
                cls.graphql_service.delete_account(
                    query_res[2])
                await query.edit_message_text(
                    BotPrompt.ACCOUNT_DELETED.value.format(
                        query_res[2]),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
            if command == "wd":
                user_name = query_res[2]
                chat_id = query_res[3]

                # Add user to the database
                cls.graphql_service.create_user(
                    Constant.BOT_ID.value, user_name)

                user, personal_account = UserRegistration.set_new_context(
                    user_name, chat_id)

                await query.edit_message_text(
                    BotPrompt.USER_SUCCESSFULLY_REGISTERED.value.format(
                        user["userName"], personal_account[0]["name"]),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )

        elif not is_yes:
            await query.edit_message_text(
                BotPrompt.SKIP_MESSAGE.value,
                parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )
            return

    @classmethod
    async def help(cls, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """
        Implementation for command
            -> /help
        To view the instruction manual
        """
        await update.message.reply_text(
            BotPrompt.INSTRUCTION_MANUAL.value, parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
        )


class HelperHandlers(HelperCommands):
    """
    Implements HelperCommands for Telegram Bot
    """

    @classmethod
    def yes_or_no(cls):
        return CallbackQueryHandler(Helpers.yes_or_no)

    @classmethod
    def help(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            HelperCommands.help), Helpers.help)
