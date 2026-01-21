import random

class Scheduler:
    """
    Attention-based scheduler instead of round-robin.
    """

    def __init__(self):
        self.process = []

    def add(self, process):
        self.processes.append(process)

    def select(self):
        if not self.processes:
            return None
        return max(self.processes, key=lambda p: p.priority())