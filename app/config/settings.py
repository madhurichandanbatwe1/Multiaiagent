import os

from dotenv import load_dotenv

load_dotenv()

class Settings:
    GROQ_API_KEY=os.getenv("GROQ_API_KEY")
    TAVILY_API_KEY=os.getenv("TAVILY_API_KEY")
    
    ALLOWED_MODEL_NAMES=["qwen/qwen3.8-27b",'openai/gpt-oss-120b']
    
settings=Settings()
