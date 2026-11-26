# Initialize LLM
from crewai import LLM
from langchain_groq import ChatGroq

from config import GEMINI

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_tokens=500,
    timeout=None,
    max_retries=2,
)

crew_llm = LLM(
    model="gemini/gemini-3.8-flash",
    api_key=GEMINI,
    max_tokens=500,
    temperature=0.7
)