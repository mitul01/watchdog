class Utils:
    """
    Contains all the common methods used across telegram bot.
    """

    @classmethod
    def get_input_from_user(cls, text_message: str) -> list:
        """
        function to get the text message from command.
        """
        return text_message.split()[1:]
