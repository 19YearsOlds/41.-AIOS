class SemanticMemory:
    def __init__(self):
        self.knowledge = {}

    def add(self, concept, meaning):
        self.knowledge[concept] = meaning