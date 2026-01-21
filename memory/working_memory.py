class WorkingMemory:
    def __init__(self):
        self.buffer = []

    def push(self, item):
        self.buffer.append(item)