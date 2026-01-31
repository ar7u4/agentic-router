import os
from dotenv import load_dotenv
from agents.base import BaseAgent
from models.domain import AgentCapability
from utils.llm import generate_with_retry

load_dotenv()

class UIAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ui_agent",
            capabilities=AgentCapability(
                name="UI Generation",
                description="Generates HTML/CSS structures for web pages.",
                supported_task_types=["web_page", "layout"]
            )
        )
    
    def _generate_response(self, input_data: str) -> str:
        prompt = f"""
        You are an expert Frontend Developer.
        Task: Create a semantic HTML5 structure with embedded CSS (in <style> tags) based on the user request.
        Request: {input_data}
        
        Requirements:
        - Responsive modern design.
        - Use placeholders {{CONTENT_PLACEHOLDER_1}}, {{CONTENT_PLACEHOLDER_2}} etc. for text content where appropriate.
        - Return ONLY the HTML code. No markdown formatting (no ```html).
        """
        return generate_with_retry(prompt)

class ContentAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="content_agent",
            capabilities=AgentCapability(
                name="Content Generation",
                description="Generates engaging marketing copy and text.",
                supported_task_types=["copywriting", "blog", "text_generation"]
            )
        )

    def _generate_response(self, input_data: str) -> str:
        prompt = f"""
        You are a Marketing Copywriter.
        Task: Write engaging content for the following request.
        Request: {input_data}
        
        Requirements:
        - Professional and engaging tone.
        - Return a VALID JSON object with keys 'headline', 'body', 'cta' if applicable.
        - Ensure it is a valid JSON string.
        """
        return generate_with_retry(prompt)

class DesignAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="design_agent",
            capabilities=AgentCapability(
                name="Visual Design",
                description="Generates prompts for images and visual assets.",
                supported_task_types=["image_generation", "visuals"]
            )
        )

    def _generate_response(self, input_data: str) -> str:
        prompt = f"""
        You are a Creative Director.
        Task: Describe an image prompt that would fit well with this request.
        Request: {input_data}
        
        Output: A detailed Dall-E/Midjourney style prompt.
        """
        return generate_with_retry(prompt)

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="research_agent",
            capabilities=AgentCapability(
                name="Deep Research",
                description="Performs research, summarization, and explanation of complex topics.",
                supported_task_types=["research", "summary", "explanation", "analysis"]
            )
        )

    def _generate_response(self, input_data: str) -> str:
        prompt = f"""
        You are a Senior Research Analyst.
        Task: Provide a comprehensive and well-structured explanation or research summary.
        Request: {input_data}
        
        Requirements:
        - Use markdown formatting (headers, bullet points).
        - Be objective and thorough.
        - Cite sources if hypothetical analysis allows.
        """
        return generate_with_retry(prompt)
