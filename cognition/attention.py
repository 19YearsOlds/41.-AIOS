class Attention:
    def allocate(self, processes):
        return sorted(processes, key=lambda p: p.priority(), reverse=True)