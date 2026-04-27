DEFAULT_MESSAGE = "Hello world!"


class MessageService:
    def __init__(self, repository):
        self._repo = repository

    def get_message(self):
        value = self._repo.get()
        return value if value is not None else DEFAULT_MESSAGE

    def set_message(self, message):
        self._repo.set(message)
