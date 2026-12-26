"""
Core GraphQL implementation to query watchdog backend service
"""
import os
import requests
from core.logger import Logger
from core.exceptions import (
    InternalServerErrorException,
    GraphQLQueryException,
    NoChatContextExistsException,
    NoAccountExistsException,
    UsernameAlreadyExistsException,
)
from core.dto import ExpenseSplitInputDTO

WATCHDOG_GRAPHQL_URL = os.environ.get('WATCHDOG_GRAPHQL_URL', 'http://localhost:8080/graphql')


class GraphQLClient:
    """
        GraphQL Client to query the watchdog backend service
    """
    logger: Logger = Logger().logger().getLogger('GraphQLClient')

    def __init__(self, url=WATCHDOG_GRAPHQL_URL):
        self.url = url

    def get_base_url(self):
        """
        Get base client url
        """
        return self.url

    def make_query(self, query, variables):
        """
        Make query response
        """
        GraphQLClient.logger.info(
            "query=%s,variables=%s", query, variables)
        request = requests.post(
            self.url, json={"query": query, "variables": variables}, timeout=600)
        err = None
        res = None
        if request.status_code == 200:
            if "errors" in request.json().keys():
                err = request.json()["errors"]
            else:
                res = request.json()["data"]
        else:
            raise GraphQLQueryException(request.status_code, query)

        return res,err


class GraphQLService:
    """
        GraphQL service wrapper to query the watchdog backend service
    """

    logger: Logger = Logger().logger().getLogger('GraphqlService')

    def __init__(self, graphql_client: GraphQLClient = GraphQLClient()) -> None:
        self.graphql_client = graphql_client

    def get_context_by_chatid(self, chat_id: str) -> dict:
        """
        Get context by chatId

        Args:
            chat_id (str): Unique id of the chat window

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            dict: Context details of present chat window
        """

        context = None
        query = """
        query CheckContext($name: String, $value: String) {
          contexts(filter: {fieldName: $name, fieldValue: $value }) {
            chatId
            user {
              userName
              userId
            }
            account {
              name
              accountId
            }
          }
        }
        """
        variables = {
            "name": "chatId",
            "value": chat_id
        }
        res, err = self.graphql_client.make_query(query, variables)

        if err is not None:
            raise InternalServerErrorException(err)

        if res is not None and len(res["contexts"]) > 0:
            context = {
                "userName": res["contexts"][0]["user"]["userName"],
                "userId": res["contexts"][0]["user"]["userId"],
                "accountName": res["contexts"][0]["account"]["name"],
                "accountId": res["contexts"][0]["account"]["accountId"]
            }

        return context

    def create_context(self, chat_id: str, bot_id: str, user_id: str, account_id: str) -> dict:
        """
        Create new context

        Args:
            chat_id (str): Unique id of the chat window
            bot_id (str): Unique id of the bot which is serving the conversation
            user_id (str): Unique name of the user
            account_id (str): Unique id of the account which currently selected

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            dict: Details of the newly created context
        """

        query = """
        mutation CreateContext($chatId: String!, $botId: ID!, $userId: ID!, $accountId: ID!) {
            createContext(context: {chatId: $chatId, botId: $botId, userId: $userId, accountId: $accountId}) {
                chatId
            }
        }
        """
        variables = {
            "chatId": chat_id,
            "botId": bot_id,
            "userId": user_id,
            "accountId": account_id
        }
        res, err = self.graphql_client.make_query(query, variables)

        if err is not None:
            raise InternalServerErrorException(err)

        return res["createContext"]

    def update_context(self, chat_id: str, bot_id: str, user_id: str, account_id: str) -> dict:
        """
        Update current context

        Args:
            chat_id (str): Unique id of the chat window
            bot_id (str): Unique id of the bot which is serving the conversation
            user_id (str): Unique name of the user
            account_id (str): Unique id of the account which currently selected

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            dict: Details of the updated current context
        """

        query = """
        mutation UppdateContext($chatIdToUpdate: ID, $chatId: String!, $botId: ID!, $userId: ID!, $accountId: ID!) {
            updateContext(chatId: $chatIdToUpdate, context: {chatId: $chatId, botId: $botId, userId: $userId, accountId: $accountId}) {
                chatId
            }
        }
        """
        variables = {
            "chatIdToUpdate": chat_id,
            "chatId": chat_id,
            "botId": bot_id,
            "userId": user_id,
            "accountId": account_id
        }
        res, err = self.graphql_client.make_query(query, variables)

        if err is not None:
            raise InternalServerErrorException(err)

        return res["updateContext"]


    def delete_context(self, chat_id: str) -> dict:
        """
        Delete context for a chatId

        Args:
            chat_id (str): Unique id of the chat window

        Raises:
            NoChatContextExistsException: No context exixts for the given chatId
            InternalServerErrorException: InternalServerError

        Returns:
            dict: Status Response for deleted context
        """

        query = """
        mutation DeleteContext($chatId: ID) {
            deleteContext(chatId: $chatId)
        }
        """
        variables = {
            "chatId": chat_id,
        }
        res, err = self.graphql_client.make_query(query, variables)

        if err is not None:
            if err[0]["extensions"]["classification"] == 'NOT_FOUND':
                raise NoChatContextExistsException(err[0]["message"])

            raise InternalServerErrorException(err)

        return res["deleteContext"]

    def create_user(self, bot_id: str, user_name: str) -> dict:
        """
        Create new user

        Args:
            bot_id (str): Bot Id using which user is getting created
            user_name (str)

        Raises:
            UsernameAlreadyExistsException: Duplicate user creation error
            InternalServerErrorException: InternalServerError

        Returns:
            dict: user details of newly created user
        """

        query = """
        mutation CreateUser($id: ID, $name: String) {
            createUser(user: {botId: $id, userName: $name}) {
            userId
            userName
            }
        }
        """
        variables = {
            "id": bot_id,
            "name": user_name
        }
        res, err = self.graphql_client.make_query(query, variables)

        if err is not None:
            if "duplicate key value violates unique constraint" in err[0]["message"]:
                err_msg = err[0]["message"]
                raise UsernameAlreadyExistsException(err_msg)

            raise InternalServerErrorException(err)

        return res["createUser"]

    def get_user_accounts(self, user_name: str) -> list:
        """
        Get user accounts by userName

        Args:
            user_name (str)

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            list: List of accounts associated with user_name
        """

        accounts = None
        query = """
        query GetUsers($filterName: String, $filterValue: String) {
            users(filter: {fieldName: $filterName, fieldValue: $filterValue}) {
            accounts {
                name
                accountId
            }
            }
        }
        """
        variables = {
            "filterName": "userName",
            "filterValue": user_name
        }
        res, err = self.graphql_client.make_query(query, variables)
        if len(res["users"]) > 0:
            accounts = res["users"][0]["accounts"]

        if err is not None:
            raise InternalServerErrorException(err)

        return accounts

    def get_user(self, user_name: str) -> dict:
        """
        Get User details

        Args:
            user_name (str)

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            dict: user details
        """

        user = None
        query = """
        query GetUsers($filterName: String, $filterValue: String) {
            users(filter: {fieldName: $filterName, fieldValue: $filterValue}) {
                userId
                userName
            }
        }
        """
        variables = {
            "filterName": "userName",
            "filterValue": user_name
        }
        res, err = self.graphql_client.make_query(query, variables)
        if len(res["users"]) > 0:
            user = res["users"][0]

        if err is not None:
            raise InternalServerErrorException(err)

        return user

    def create_account(self, user_ids: set[str], acc_name: str) -> dict:
        """
        Create new account

        Args:
            user_id (set(str)): Set of Unique user Ids that are part of the account
            acc_name (str): Name of the new account

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            dict: account details of newly created account
        """

        query = """
        mutation CreateAccount($user_ids: [ID], $name: String) {
            createAccount(account: {name: $name, userIds: $user_ids}) {
            accountId
            name
            }
        }
        """
        variables = {
            "user_ids": list(user_ids),
            "name": acc_name
        }
        res, err = self.graphql_client.make_query(query, variables)

        if err is not None:
            raise InternalServerErrorException(err)

        return res["createAccount"]

    def get_account(self, acc_name: str) -> dict:
        """
        Get Account details

        Args:
            acc_name (str)

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            dict: user details
        """

        account = None
        query = """
        query GetAccounts($filterName: String, $filterValue: String) {
            accounts(filter: {fieldName: $filterName, fieldValue: $filterValue}) {
                accounts{
                    accountId
                    name
                }
                userId
                userName
            }
        }
        """
        variables = {
            "filterName": "name",
            "filterValue": acc_name
        }
        res, err = self.graphql_client.make_query(query, variables)
        if len(res["accounts"]) > 0:
            account = res["accounts"][0]

        if err is not None:
            raise InternalServerErrorException(err)

        return account

    def delete_account(self, acc_id: str) -> dict:
        """
        Delete context for a chatId

        Args:
            acc_id (str): Unique id of the account

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            dict: Status Response for deleted context
        """

        query = """
        mutation DeleteAccount($accId: ID) {
            deleteAccount(accountId: $accId)
        }
        """
        variables = {
            "accId": acc_id,
        }
        res, err = self.graphql_client.make_query(query, variables)

        if err is not None:
            if err[0]["extensions"]["classification"] == 'NOT_FOUND':
                raise NoAccountExistsException(err[0]["message"])

            raise InternalServerErrorException(err)

        return res["deleteAccount"]

    def add_expense(self, account_id: str, amount: float, expense_name: str, paid_by_user_id: str, expense_split: list[ExpenseSplitInputDTO]) -> dict:
        query = """
        mutation CreatExpense($account_id: ID, $amount: Float, $name: String, $paid_by_user_id: ID, $expense_split: [ExpenseSplitInput]) {
            createExpense(expense: {accountId: $account_id, name: $name, amount: $amount, paidByUserId: $paid_by_user_id, expenseSplit: $expense_split}) {
            name
            amount
            }
        }
        """
        variables = {
            "account_id": account_id,
            "amount": amount,
            "name": expense_name,
            "paid_by_user_id": paid_by_user_id,
            "expense_split": expense_split
        }
        res, err = self.graphql_client.make_query(query, variables)

        if err is not None:
            raise InternalServerErrorException(err)

        return res["createExpense"]

    def expense_summary(self, user_name: str) -> dict:
        """
        Get expense summary for a user

        Args:
            user_name (str)

        Raises:
            InternalServerErrorException: InternalServerError

        Returns:
            dict: user details
        """

        user = None
        query = """
        query GetUsers($filterName: String, $filterValue: String) {
            users(filter: {fieldName: $filterName, fieldValue: $filterValue}) {
                totalExpensesPaid {
                amount
                name
                createdAt
                account {
                    name
                    }
                }
            }
        }
        """
        variables = {
            "filterName": "userName",
            "filterValue": user_name
        }
        res, err = self.graphql_client.make_query(query, variables)
        if len(res["users"]) > 0:
            user = res["users"][0]

        if err is not None:
            raise InternalServerErrorException(err)

        return user
