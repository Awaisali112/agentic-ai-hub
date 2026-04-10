from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel

def get_ollama_model():
    client = AsyncOpenAI(
    base_url="http://localhost:11434/v1", 
    api_key="ollama"
    )
    local_model = OpenAIChatCompletionsModel(
    model="qwen3.5:cloud",
    openai_client=client,
)
    return local_model

