from telegram import Update
from telegram.ext import CommandHandler, ContextTypes


class Expense:
    @classmethod
    async def add_expense(cls, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """
        Function to add expense of the user. User Inputs the expense in the format
        /ae <expense_name> <amount>
        """
        # TODO add expense to the database

    @classmethod
    async def update_expense(cls, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """
        Function to update an expense, user inputs the expense in the format
        /ue <expense_id> <expense_name> <amount>
        """
        # TODO update expense to the database

    @classmethod
    async def delete_expense(cls, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """
        Function to delete an expense , user inputs the expense in the format
        /de <expense_id>
        """
        # TODO delete expense to the database

    @classmethod
    def add_expense_handler(cls):
        return CommandHandler("ae", cls.add_expense)

    @classmethod
    def update_expense_handler(cls):
        return CommandHandler("ue", cls.update_expense)

    @classmethod
    def delete_expense_handler(cls):
        return CommandHandler("de", cls.delete_expense)
