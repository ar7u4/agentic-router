from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class AgentCapability(BaseModel):
    name: str
    description: str
    supported_task_types: List[str]

class TaskClassification(BaseModel):
    request_id: str
    task_type: str = Field(..., description="The broad category of the task (e.g., 'web_page', 'text_generation', 'image_generation')")
    sub_tasks: List[str] = Field(..., description="List of specific sub-tasks to be performed")
    complexity: str = Field(..., description="Estimated complexity: 'low', 'medium', 'high'")
    recommended_agents: List[str] = Field(..., description="List of agent names recommended for this task")
    output_format: str = Field(..., description="Desired output format (e.g., 'html', 'markdown', 'json')")

class AgentExecutionRecord(BaseModel):
    agent_name: str
    sub_task: str
    input_summary: str
    output: Any
    latency_ms: float
    cost_estimate: float

class ContextObject(BaseModel):
    user_goal: str
    constraints: List[str]
    current_step: int
    derived_requirements: Dict[str, Any] = Field(default_factory=dict)
    history: List[AgentExecutionRecord] = Field(default_factory=list)

class ExecutionPlan(BaseModel):
    steps: List[Dict[str, Any]] = Field(..., description="List of steps, each containing 'agent' and 'subtask'")
