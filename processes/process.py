class Process:
    def __init__(self, pid):
        self.pid = pid

    def priority(self):
        raise NotImplementedError
    
    def execute(self, decision):
        raise NotImplementedError