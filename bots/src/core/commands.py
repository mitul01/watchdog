"""
Collection of all Watchdog Commands & Watchdog Command Pallete
"""

from abc import ABC, abstractmethod


class WatchDogBotCommandPallete:
    """
    Watchdog Command Pallete management
    """

    COMMANDS = {}

    @classmethod
    def register_command(cls, handler_function: object, handler_message: str):
        """
        Register a new command to WatchDogBotCommandPallete

        Args:
            handler_func (object):
                Abstract method to be implemented for the provided handler message
            handler_msg (str):
                Input handler message to which bot will respond to using handler function
        """
        WatchDogBotCommandPallete().COMMANDS[handler_function] = handler_message

    @classmethod
    def get_command(cls, handler_func: object) -> str:
        """

        Args:
            handler_func (object): Abstract method implemented for corresponding command

        Returns:
            str: Handler message registered corresponding to the handler function
        """
        return cls.COMMANDS.get(handler_func)


def command(handler_msg):
    """
    Decorator function to register commands to the WatchDogBotCommandPallete
    """
    def inner(func):
        WatchDogBotCommandPallete.register_command(func, handler_msg)
        return func
    return inner


class UserCommands(ABC):
    """
    Interface to maintain User Commands
    """

    @abstractmethod
    @command("hi")
    def greetings(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/hi'
        """

    @abstractmethod
    @command("watchdog")
    def login(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/watchdog <username>'
        """

    @abstractmethod
    @command("cancel")
    def cancel(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/cancel'
        """

    @abstractmethod
    @command("logout")
    def logout(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/logout'
        """

class AccountCommands(ABC):
    """
    Interface to maintain Account Commands
    """

    @abstractmethod
    @command("a")
    def get_account(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/a'
        """

    @abstractmethod
    @command("na")
    def new_account(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/na <acc-name>'
        """

    @abstractmethod
    @command("la")
    def list_accounts(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/la'
        """

    @abstractmethod
    @command("da")
    def delete_account(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/da <acc-name>'
        """

    @abstractmethod
    @command("sa")
    def switch_account(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/sa <acc-name>'
        """

class ExpenseCommands(ABC):
    """
    Interface to maintain Expense Commands
    """
    @abstractmethod
    @command("e")
    def update_expense(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command /e and /e <exp-name> <amt>
        """

    @abstractmethod
    @command("es")
    def expense_summary(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command /es
        """

class HelperCommands(ABC):
    """
    Interface to maintain Helper Commands
    """
    @abstractmethod
    @command("yes/no")
    def yes_or_no(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command inline buttons yes/no
        """

    @abstractmethod
    @command("help")
    def help(self, *args, **kwargs):
        """
        Abstract method registered corresponding to the command '/help'
        """
