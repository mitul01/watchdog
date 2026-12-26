"""
Implementation of expense commands for telegram bot
"""
import telegram
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CommandHandler, ContextTypes
from core.prompts import BotPrompt
from core.graphql import GraphQLService
from core.commands import WatchDogBotCommandPallete, ExpenseCommands
from core.exceptions import (
    InternalServerErrorException,
    GraphQLQueryException,
)
from core.logger import Logger
from core.dto import ExpenseSplitInputDTO
from telegram_bot.utils.utils import Utils
from telegram_bot.utils.constants import Constant

logger: Logger = Logger.logger().getLogger('ExpenseHandler')

class Expense:
    """
    Class Expense contains command handlers for handling expenses
    """
    graphql_service = GraphQLService()

    @classmethod
    async def update_expense(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /e or /e <exp-name> <amt>
        Add or update the expense for the current account
        """
        try:
            chat_id = update.message.chat.id
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)
            input_msg = Utils.get_input_from_user(update.message.text)
            if len(input_msg) == 0:
                return
                # display expense list
            elif len(input_msg) != 2:
                await update.message.reply_text(
                    BotPrompt.WRONG_COMMAND_ENTERED.value.format(
                        "`/e <exp-name> <amt>`"
                    ),
                    parse_mode=telegram.constants.ParseMode.MARKDOWN_V2
                )
                return
            expense_name: str = input_msg[0]
            amount: float = float(input_msg[1])
            if watchdog_context is not None:
                account_id = watchdog_context["accountId"]
                account_name = watchdog_context["accountName"]
                user_id = watchdog_context["userId"]
                expense_split: list[ExpenseSplitInputDTO] = [{
                    "userId": user_id,
                    "amount": amount
                }]
                cls.graphql_service.add_expense(account_id,amount,
                                        expense_name,user_id,expense_split)
                await update.message.reply_text(
                    BotPrompt.EXPENSE_ADDED.value.format(expense_name,
                                        str(int(amount)),account_name),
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
    async def expense_summary(cls, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """
        Implementation for command
            -> /es
        Get expense summary for currently logged in user
        """
        try:
            chat_id = update.message.chat.id
            watchdog_context = cls.graphql_service.get_context_by_chatid(
                chat_id)

            if watchdog_context is not None:
                user_name = watchdog_context["userName"]

                expenses = cls.graphql_service.expense_summary(user_name)
                total_expense_amt,expenses_per_account = Utils.sum_expenses_by_account(
                                    expenses["totalExpensesPaid"])
                expenses_per_account_str = r''' \ ''' + "\n"
                for acc,amt in expenses_per_account.items():
                    expenses_per_account_str += r''' \- {0} \-\-\> {1} \ '''.format(acc,str(int(amt))) + " \n "
                await update.message.reply_text(
                    BotPrompt.EXPENSE_SUMMARY.value.format(
                        str(int(total_expense_amt)),expenses_per_account_str),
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

class ExpenseHandlers(ExpenseCommands):
    """
    Implements ExpenseCommands for Telegram Bot
    """
    @classmethod
    def update_expense(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            ExpenseCommands.update_expense), Expense.update_expense)

    @classmethod
    def expense_summary(cls):
        return CommandHandler(WatchDogBotCommandPallete.get_command(
            ExpenseCommands.expense_summary), Expense.expense_summary)
