"""
Implementation of user registration commands for telegram bot
"""
import telegram
from telegram import ReplyKeyboardRemove, Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CommandHandler, ContextTypes
from core.prompts import BotPrompt
from core.graphql import GraphQLService
from core.commands import WatchDogBotCommandPallete, UserCommands
from core.exceptions import (
    InternalServerErrorException,
    GraphQLQueryException,
    NoChatContextExistsException,
    UsernameAlreadyExistsException,
)
from core.logger import Logger
from telegram_bot.utils.utils import Utils
from telegram_bot.utils.constants import Constant

logger: Logger = Logger.logger().getLogger('UserRegistration')


class UserRegistration:
    """
    Class UserRegistration contains command handlers for registering users.
    """
    graphql_service = GraphQLService()

    @classmethod
    async def bot_greetings(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /hi
        Start the conversation with user and ask them to register if not registered
        """
        try:
            chat_id = update.message.chat.id
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)
            if watchdog_context is not None:
                user_name = watchdog_context["userName"]
                account_name = watchdog_context["accountName"]
                logger.info("User %s logged in to account %s",
                            user_name, account_name)
                await update.message.reply_text(
                    BotPrompt.USER_ALREADY_REGISTERED.value.format(
                        user_name, account_name),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
            else:
                await update.message.reply_text(
                    BotPrompt.BOT_GREETINGS.value,
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
        except (InternalServerErrorException, GraphQLQueryException) as e:
            logger.error(e)
            await update.message.reply_text(
                BotPrompt.ERROR_MESSAGE.value, parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )

    @classmethod
    async def user_registration(cls, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """
        Implementation for command
            -> /watchdog <username>
        Stores the user's details and prompts instruction to save the expenses
        """

        try:
            chat_id = update.message.chat.id
            input_msg = Utils.get_input_from_user(update.message.text)
            if len(input_msg) != 1:
                await update.message.reply_text(
                    BotPrompt.WRONG_COMMAND_ENTERED.value.format(
                        "`/watchdog <username>`"
                    ),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
                return
            input_user_name: str = input_msg[0]
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)
            user_name, account_name = None, None
            if watchdog_context is not None:
                user_name = watchdog_context["userName"]
                account_name = watchdog_context["accountName"]

            if user_name is not None and user_name == input_user_name:
                await update.message.reply_text(
                    BotPrompt.USER_ALREADY_REGISTERED.value.format(
                        user_name, account_name),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
            elif user_name is not None and user_name != input_user_name:
                await update.message.reply_text(
                    BotPrompt.USER_CONTEXT_PRESENT.value.format(user_name),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
            elif user_name is None:
                logger.info(
                    "User Registration request from %s with chat ID: %s",
                    input_user_name, update.message.chat.id)

                # Check if user exists
                user = cls.graphql_service.get_user(input_user_name)
                if user is None:
                    await update.message.reply_text(
                        BotPrompt.USER_CREATION_CONFIRMATION.value.format(
                            input_user_name),
                        parse_mode=telegram.constants.ParseMode.MARKDOWN_V2,
                        reply_markup=InlineKeyboardMarkup([[
                            InlineKeyboardButton(
                                "Yes", callback_data="yes_wd_" +
                                    input_user_name + "_" + str(chat_id)),
                            InlineKeyboardButton(
                                "No", callback_data="no_wd_" + input_user_name),
                        ]]))
                    return

                user, personal_account = cls.set_new_context(
                    user["userName"], chat_id)

                await update.message.reply_text(
                    BotPrompt.USER_SUCCESSFULLY_REGISTERED.value.format(
                        user["userName"], personal_account[0]["name"]),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )

        except UsernameAlreadyExistsException as err:
            logger.error(
                "Unable to register the user due to the exception: %s", err)
            await update.message.reply_text(
                BotPrompt.USERNAME_TAKEN.value,
                parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )

        except (InternalServerErrorException, GraphQLQueryException) as err:
            logger.error(
                "Unable to register the user due to the exception: %s", err)
            await update.message.reply_text(
                BotPrompt.ERROR_MESSAGE.value,
                parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )

    @classmethod
    async def cancel(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /cancel
        Cancels and ends the conversation
        """
        await update.message.reply_text(
            BotPrompt.CANCEL_MESSAGE.value,
            reply_markup=ReplyKeyboardRemove(),
            parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
        )

    @classmethod
    async def logout(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /logout
        Logout current user in chat context
        """

        try:
            chat_id = update.message.chat.id

            # Delete the current context for chatId
            _ = cls.graphql_service.delete_context(chat_id)

            await update.message.reply_text(
                BotPrompt.LOGOUT_MESSAGE.value,
                reply_markup=ReplyKeyboardRemove(),
                parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )
        except NoChatContextExistsException as e:
            logger.error(e)
            await update.message.reply_text(
                BotPrompt.NO_CONTEXT_FOUND.value,
                parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )
        except (InternalServerErrorException, GraphQLQueryException) as e:
            logger.error(e)
            await update.message.reply_text(
                BotPrompt.ERROR_MESSAGE.value, parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )

    @classmethod
    def set_new_context(cls, user_name: str, chat_id: str):
        """
        Create a new context for the current chart window

        Args:
            user_name (str)
            chat_id (str): Unique Id of the current chat windowd

        Returns:
        """

        user = cls.graphql_service.get_user(user_name)

        # Get personal account details
        accounts = cls.graphql_service.get_user_accounts(
            user_name)
        personal_account = [
            acc for acc in accounts if acc.get('name') == 'PERSONAL']

        # Create Context
        _ = cls.graphql_service.create_context(
            chat_id, Constant.BOT_ID.value,
            user["userId"], personal_account[0]["accountId"])

        return user, personal_account


class UserHandlers(UserCommands):
    """
    Implements UserCommands for Telegram Bot
    """

    @classmethod
    def greetings(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            UserCommands.greetings), UserRegistration.bot_greetings)

    @classmethod
    def login(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            UserCommands.login), UserRegistration.user_registration)

    @classmethod
    def cancel(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            UserCommands.cancel), UserRegistration.cancel)

    @classmethod
    def logout(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            UserCommands.logout), UserRegistration.logout)
