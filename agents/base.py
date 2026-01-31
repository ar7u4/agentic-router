import logging
import time
from abc import ABC, abstractmethod
from typing import Any, Dict
from models.domain import AgentCapability, AgentExecutionRecord

class BaseAgent(ABC):
    def __init__(self, name: str, capabilities: AgentCapability, model_name: str = "gemini-1.5-flash"):
        self.name = name
        self.capabilities = capabilities
        self.model_name = model_name
        self.logger = logging.getLogger(f"agent.{name}")

    def execute(self, input_data: str) -> AgentExecutionRecord:
        start_time = time.time()
        self.logger.info(f"Agent {self.name} started execution.")
        
        try:
            output = self._generate_response(input_data)
        except Exception as e:
            self.logger.error(f"Agent {self.name} failed: {e}")
            output = f"Error: {str(e)}"

        end_time = time.time()
        latency = (end_time - start_time) * 1000

        return AgentExecutionRecord(
            agent_name=self.name,
            sub_task="generic_execution", # Can be refined by caller
            input_summary=input_data[:50] + "...",
            output=output,
            latency_ms=latency,
            cost_estimate=0.0 # Placeholder
        )

    @abstractmethod
    def _generate_response(self, input_data: str) -> Any:
        pass

class AgentRegistry:
    def __init__(self):
        self._agents: Dict[str, BaseAgent] = {}

    def register_agent(self, agent: BaseAgent):
        self._agents[agent.name] = agent
        print(f"Registered agent: {agent.name}")

    def get_agent(self, name: str) -> BaseAgent:
        return self._agents.get(name)

    def list_agents(self):
        return [
            {"name": name, "capabilities": agent.capabilities.dict()}
            for name, agent in self._agents.items()
        ]
