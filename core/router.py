from typing import List, Dict
import json
from models.domain import TaskClassification, ExecutionPlan
from agents.base import AgentRegistry
from utils.llm import generate_with_retry

class AgentRouter:
    def __init__(self, registry: AgentRegistry):
        self.registry = registry

    def route(self, classification: TaskClassification, original_prompt: str) -> ExecutionPlan:
        """
        Uses an LLM to generate a dynamic execution plan based on the classification and original prompt.
        """
        
        # 1. Construct the prompt for the Router LLM
        agents_info = self.registry.list_agents()
        agents_str = json.dumps(agents_info, indent=2)
        
        prompt = f"""
        You are an Expert AI Orchestrator.
        Your goal is to create a step-by-step Execution Plan to fulfill the User Request.
        
        User Request: "{original_prompt}"
        Detected Intent: {classification.task_type}
        
        Available Agents:
        {agents_str}
        
        Rules:
        1. Break the request into logical steps.
        2. Assign each step to the MOST suitable agent.
        3. Ensure dependencies are clear.
        4. If the request is complex (e.g. "Research X and then build a site"), make sure to use the ResearchAgent first.
        5. Return a strict JSON object with a 'steps' list.
        6. NO MARKDOWN. NO EXPLANATION. ONLY JSON.
        
        JSON Structure:
        {{
            "steps": [
                {{
                    "step_id": 1,
                    "agent": "agent_name",
                    "subtask": "Detailed instruction",
                    "reasoning": "Why"
                }}
            ]
        }}
        """
        
        try:
            # 2. Call LLM
            response_text = generate_with_retry(prompt)
            
            # 3. Parse JSON (Robust)
            # Find the first '{' and last '}'
            start_index = response_text.find('{')
            end_index = response_text.rfind('}')
            
            if start_index != -1 and end_index != -1:
                json_str = response_text[start_index:end_index+1]
                data = json.loads(json_str)
                return ExecutionPlan(steps=data.get("steps", []))
            else:
                raise ValueError("No JSON found in response")
            
        except Exception as e:
            print(f"Intelligent Routing Failed: {e}")
            print("Falling back to Rule-Based Routing...")
            return self._fallback_route(classification)

    def _fallback_route(self, classification: TaskClassification) -> ExecutionPlan:
        # Fallback for when LLM fails (Quota/Error) or mock mode
        steps = []
        task_str = classification.task_type.lower()
        
        # 1. Research / Information
        if any(x in task_str for x in ["research", "explain", "analyze", "summary"]):
             steps.append({
                "step_id": 1,
                "agent": "research_agent",
                "subtask": f"Research logic for: {classification.task_type}",
                "reasoning": "Fallback routing for research."
            })
             
        # 2. Web / UI / Design
        if any(x in task_str for x in ["web", "page", "landing", "ui", "site"]):
            steps.append({
                "step_id": len(steps) + 1,
                "agent": "content_agent",
                "subtask": "Generate website copy",
                "reasoning": "Content first for fallback."
            })
            steps.append({
                "step_id": len(steps) + 1,
                "agent": "ui_agent",
                "subtask": "Generate HTML structure",
                "reasoning": "UI second for fallback."
            })
            
        # 3. If nothing matched yet, just Chat
        if not steps:
             steps.append({
                "step_id": 1,
                "agent": "content_agent",
                "subtask": f"Handle request: {classification.task_type}",
                "reasoning": "Generic fallback."
            })
            
        return ExecutionPlan(steps=steps)
