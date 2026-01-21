from math.utility import expected_utility

class PolicyEngine:
    """
    Core decision-making system of the OS.
    """

    def evaluate(self, process):
        utility = expected_utility(
            process.reward_estimate(),
            process.cost_estimate(),
            process.risk_estimate()
        )
        return utility