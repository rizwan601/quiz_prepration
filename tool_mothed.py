from agents import Agent, Runner, RunContextWrapper, OpenAIChatCompletionsModel, function_tool, ModelSettings
from dotenv import load_dotenv
import os
from openai import AsyncOpenAI



load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
client = AsyncOpenAI(api_key=GOOGLE_API_KEY, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
print("client",client)


def is_weather_enabled(ctx: RunContextWrapper, start_agent: Agent):
    
    return False

@function_tool(is_enabled=True)
def get_weather(
    city: str
) -> str:
    raise Exception("Not implemented")

agent = Agent(
    name="assistant",
    instructions="You are a helpful assistant that can answer questions and help with tasks.",
    model=OpenAIChatCompletionsModel(
        model="gemini-2.0-flash", 
        openai_client=clientx
        
    ),
    model_settings=ModelSettings(tool_choice="none"),
    tools=[get_weather],
)
result = Runner.run_sync(agent,"what is the weather in pakistan ")
print(result.final_output)
