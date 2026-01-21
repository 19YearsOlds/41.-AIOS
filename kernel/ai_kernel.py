from kernel.scheduler import Scheduler
from kernel.memory_manager import MemoryManager
from kernel.policy_engine import PolicyEngine
from utils.logger import log

class AIKernel:
    """
    The AI Kernel replaces a traditional OS kernel.
    All decisions are policy-driven, not rule-driven.
    """

    def __init__(self):
        self.scheduler = Scheduler()
        self.memory = MemoryManager()
        self.policy = PolicyEngine()

    def register_process(self, process):
        log(f"Registering process {process.pid}")
        self.scheduler.add(process)

    def tick(self):
        process = self.scheduler.select()
        if process:
            decision = self.policy.evaluate(process)
            process.execute(decision)