class SysCall:
    """
    System calls are interpreted, not executed blindly.
    """

    def request(self, process, intent):
        return f"Evaluating intent: {intent}"