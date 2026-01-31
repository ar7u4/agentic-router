import os
from dotenv import load_dotenv

load_dotenv(override=True)

class Config:
    # Providers: 'gemini', 'openai', 'deepseek'
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini").lower()
    
    # Gemini Config
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "gemini-2.0-flash")
    
    # OpenAI / DeepSeek Config
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or os.getenv("DEEPSEEK_API_KEY")
    # For DeepSeek, usually "https://api.deepseek.com/v1" or similar
    OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1") 
    
    # Common Model Name
    # If using DeepSeek, might be "deepseek-chat" or "deepseek-coder"
    # If using OpenAI, might be "gpt-4o"
    MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.0-flash") 

    # Retry settings
    MAX_RETRIES = 3
    RETRY_DELAY = 1
