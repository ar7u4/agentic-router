import google.generativeai as genai
import json
import uuid
from models.domain import TaskClassification
from utils.llm import generate_with_retry

class TaskClassifier:
    def __init__(self, api_key: str):
        # Configuration is handled globally/in utils now, but we keep api_key init for main compat
        self.api_key = api_key 

    def classify(self, user_prompt: str) -> TaskClassification:
        prompt = f"""
        Analyze the following User Request and classify it into a structured task.
        
        User Request: "{user_prompt}"
        
        Available Agents:
        - ui_agent: Builds HTML/CSS layouts.
        - content_agent: Writes text/copy.
        - design_agent: Creates image prompts.
        - research_agent: Answers questions, explains topics, provides summaries.
        
        Return a valid JSON object matching this structure:
        {{
            "task_type": "string",
            "sub_tasks": ["string", "string"],
            "complexity": "low" | "medium" | "high",
            "recommended_agents": ["agent_name", "agent_name"],
            "output_format": "html" | "text" | "json"
        }}
        
        Constraints:
        - If the user wants a website/landing page, you MUST recommend 'ui_agent' AND 'content_agent'.
        - If asking for info/research, recommend 'research_agent'.
        - If just creative writing, 'content_agent'.
        - Return ONLY JSON.
        """
        
        try:
            response_text = generate_with_retry(prompt)
            cleaned_text = response_text.replace("```json", "").replace("```", "").strip()
            data = json.loads(cleaned_text)
            
            return TaskClassification(
                request_id=str(uuid.uuid4()),
                **data
            )
        except Exception as e:
            print(f"Classification failed or fallback needed: {e}")
            # Fallback
            return TaskClassification(
                request_id=str(uuid.uuid4()),
                task_type="unknown",
                sub_tasks=["generic_execution"],
                complexity="low",
                recommended_agents=["content_agent"], # Default to chat
                output_format="text"
            )
