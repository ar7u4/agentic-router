import google.generativeai as genai
import time
import logging
from openai import OpenAI
from config import Config

logger = logging.getLogger(__name__)

# Initialize Gemini if configured
if Config.LLM_PROVIDER == "gemini":
    if Config.GEMINI_API_KEY:
        genai.configure(api_key=Config.GEMINI_API_KEY)
    else:
        logger.error("GEMINI_API_KEY not found.")

def generate_with_retry(prompt: str, model_name: str = Config.MODEL_NAME) -> str:
    """
    Generates content using the configured provider (Gemini, OpenAI, or DeepSeek).
    """
    for attempt in range(Config.MAX_RETRIES):
        try:
            if Config.LLM_PROVIDER == "gemini":
                return _generate_gemini(prompt, model_name)
            elif Config.LLM_PROVIDER in ["openai", "deepseek", "groq"]:
                return _generate_openai(prompt, model_name)
            else:
                raise ValueError(f"Unknown LLM_PROVIDER: {Config.LLM_PROVIDER}")
                
        except Exception as e:
            logger.warning(f"Generation failed ({Config.LLM_PROVIDER}) attempt {attempt + 1}: {e}")
            if attempt == Config.MAX_RETRIES - 1:
                logger.error("Max retries reached.")
                raise e
            time.sleep(Config.RETRY_DELAY * (attempt + 1))
    
    return ""

def _generate_gemini(prompt: str, model_name: str) -> str:
    # Gemini usually expects a specific model format
    if "gemini" not in model_name and "flash" not in model_name:
         # Fallback default if user switched provider but kept old model name
         model_name = Config.GEMINI_MODEL_NAME

    model = genai.GenerativeModel(model_name)
    response = model.generate_content(prompt)
    return response.text

def _generate_openai(prompt: str, model_name: str) -> str:
    client = OpenAI(
        api_key=Config.OPENAI_API_KEY,
        base_url=Config.OPENAI_BASE_URL
    )
    
    if "gemini" in model_name:
         # Fallback if user switched provider but kept old model name
         # Use a sensible default for the provider
         if Config.LLM_PROVIDER == "deepseek":
             model_name = "deepseek-chat"
         else:
             model_name = "gpt-4o"

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
