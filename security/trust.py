class TrustModel:
    def __init__(self):
        self.trust_scores = {}

    def update(self, pid, delta):
        self.trust_scores[pid] = self.trust_scores.get(pid, 0) + delta