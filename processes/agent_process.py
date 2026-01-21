from processes.process import Process
import random

class AgentProcess(Process):
    """
    AI-native process with goals.
    """

    def __init__(self, pid):
        super().__init__(pid)
        self.goal_strength = random.uniform(0.3, 1.0)

    def priority(self):
        return self.goal_strength
    
    def reward_estimate(self):
        return self.goal_strength * 10
    
    def cost_estimate(self):
        return random.uniform(1, 5)
    
    def risk_estimate(self):
        return random.uniform(0.1, 0.4)
    
    def execute(self, decision):

        pass