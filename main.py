from kernel.ai_kernel import AIKernel
from processes.agent_process import AgentProcess

kernel = AIkernel()

for i in range(5):
    kernel.register_process(AgentProcess(pid=i))

for _ in range(10):
    kernel.tick()