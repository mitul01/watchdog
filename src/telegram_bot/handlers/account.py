"""
Implementation of accounts commands for telegram bot
"""

import telegram
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CommandHandler, ContextTypes
from core.prompts import BotPrompt
from core.graphql import GraphQLService
from core.commands import WatchDogBotCommandPallete, AccountCommands
from core.exceptions import (
    InternalServerErrorException,
    GraphQLQueryException,
)
from core.logger import Logger
from telegram_bot.utils.utils import Utils
from telegram_bot.utils.constants import Constant

logger: Logger = Logger.logger().getLogger('AccountHandler')


class Account():
    """
    Class Account contains command handlers for user accounts.
    """

    graphql_service = GraphQLService()

    @classmethod
    async def get_account(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /a
        Return the current account set from the context for the current chat windows
        """
        try:
            chat_id = update.message.chat.id
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)
            if watchdog_context is not None:
                account_name = watchdog_context["accountName"]
                await update.message.reply_text(
                    BotPrompt.USER_SELECTED_ACCOUNT.value.format(
                        account_name),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
            else:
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
    async def new_account(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /na <acc-name>
        Create a new personal account
        """
        try:
            chat_id = update.message.chat.id
            input_msg = Utils.get_input_from_user(update.message.text)
            if len(input_msg) != 1:
                await update.message.reply_text(
                    BotPrompt.WRONG_COMMAND_ENTERED.value.format(
                        "`/na <acc-name>`"
                    ),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
                return
            input_acc_name: str = input_msg[0]
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)
            if watchdog_context is not None:
                user_ids = set()
                user_ids.add(watchdog_context["userId"])
                res = cls.graphql_service.create_account(
                    user_ids, input_acc_name)
                await update.message.reply_text(
                    BotPrompt.NEW_ACCOUNT_CREATED.value.format(
                        res["name"]),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
            else:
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
    async def switch_account(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /sa <acc-name>
        Return the current account set from the context for the current chat windows
        """
        try:
            chat_id = update.message.chat.id
            input_msg = Utils.get_input_from_user(update.message.text)
            if len(input_msg) != 1:
                await update.message.reply_text(
                    BotPrompt.WRONG_COMMAND_ENTERED.value.format(
                        "`/sa <acc-name>`"
                    ),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
                return
            input_acc_name: str = input_msg[0]
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)
            if watchdog_context is not None:
                accounts = cls.graphql_service.get_user_accounts(
                    watchdog_context["userName"])
                selected_account = [
                    acc for acc in accounts if acc.get('name') == input_acc_name]

                if len(selected_account) == 0:
                    await update.message.reply_text(
                        BotPrompt.ACCOUNT_DOES_NOT_EXIST.value.format(
                            input_acc_name, watchdog_context["userName"]),
                        parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                    )
                    return

                cls.graphql_service.update_context(
                    chat_id, Constant.BOT_ID.value,
                    watchdog_context["userId"], selected_account[0]["accountId"])

                await update.message.reply_text(
                    BotPrompt.USER_SELECTED_ACCOUNT.value.format(
                        selected_account[0]["name"]),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
            else:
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
    async def list_accounts(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /la
        Return the list of accounts for currently logged in user
        """
        try:
            chat_id = update.message.chat.id
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)
            if watchdog_context is not None:
                accounts = cls.graphql_service.get_user_accounts(
                    watchdog_context["userName"])
                account_names_list = [r'''\ ''' + " \n "]
                for acc in accounts:
                    if acc["name"] == watchdog_context["accountName"]:
                        account_names_list.append(
                            r"\- " + "*" + acc["name"] + "*" + r''' \(Current Account\) ''')
                        account_names_list.append(r''' \ ''' + " \n ")
                    else:
                        account_names_list.append(r'''\- ''' + acc["name"])
                        account_names_list.append(r''' \ ''' + " \n ")
                account_names = ' '.join([str(acc_name)
                                          for acc_name in account_names_list])
                await update.message.reply_text(
                    BotPrompt.LIST_ACCOUNTS.value.format(
                        watchdog_context["userName"], account_names),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
            else:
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
    async def delete_account(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /da <acc-name>
        Delete an account for the user
        """
        try:
            chat_id = update.message.chat.id
            input_msg = Utils.get_input_from_user(update.message.text)
            if len(input_msg) != 1:
                await update.message.reply_text(
                    BotPrompt.WRONG_COMMAND_ENTERED.value.format(
                        "`/da <acc-name>`"
                    ),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
                return
            input_acc_name: str = input_msg[0]
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)
            if watchdog_context is not None:
                accounts = cls.graphql_service.get_user_accounts(
                    watchdog_context["userName"])
                account_to_delete = [
                    acc for acc in accounts if acc.get('name') == input_acc_name]

                if len(account_to_delete) == 0:
                    await update.message.reply_text(
                        BotPrompt.ACCOUNT_DOES_NOT_EXIST.value.format(
                            input_acc_name, watchdog_context["userName"]),
                        parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                    )
                    return

                if account_to_delete[0]["name"] == watchdog_context["accountName"]:
                    await update.message.reply_text(
                        BotPrompt.CANNOT_DELETE_CURRENT_ACCOUNT.value.format(
                            input_acc_name, watchdog_context["userName"]),
                        parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                    )
                    return

                await update.message.reply_text(
                    BotPrompt.ACCOUNT_DELETE_CONFIRMATION.value.format(
                        account_to_delete[0]["name"]),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2,
                    reply_markup=InlineKeyboardMarkup([[
                        InlineKeyboardButton(
                            "Yes", callback_data="yes_da_" + account_to_delete[0]["accountId"]),
                        InlineKeyboardButton(
                            "No", callback_data="no_da_" + account_to_delete[0]["accountId"]),
                    ]])
                )

            else:
                await update.message.reply_text(
                    BotPrompt.NO_CONTEXT_FOUND.value,
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
        except (InternalServerErrorException, GraphQLQueryException) as e:
            logger.error(e)
            await update.message.reply_text(
                BotPrompt.ERROR_MESSAGE.value, parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
            )


class AccountHandlers(AccountCommands):
    """
    Implements AccountCommands for Telegram Bot
    """

    @classmethod
    def get_account(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            AccountCommands.get_account), Account.get_account)

    @classmethod
    def new_account(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            AccountCommands.new_account), Account.new_account)

    @classmethod
    def switch_account(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            AccountCommands.switch_account), Account.switch_account)

    @classmethod
    def list_accounts(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            AccountCommands.list_accounts), Account.list_accounts)

    @classmethod
    def delete_account(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            AccountCommands.delete_account), Account.delete_account)
