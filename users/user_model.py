class UserModel:
    """
    AI's internal theory of the user.
    """

    def __init__(self):
        self.preferences = {}

    def update(self, signal):
        self.preferences[signal] = self.preferences.get(signal, 0) + 1