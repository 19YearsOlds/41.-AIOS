class MemoryManager:
    """
    Memory is symbolic, not address-based.
    """

    def __init__(self):
        self.objects = {}

    def store(self, key, value):
        self.objects[key] = value

    def retrieve(self, key):
        return self.objects.get(key)