from agents import Agent, Runner,OpenAIChatCompletionsModel,enable_verbose_stdout_logging
from openai import AsyncOpenAI
from dotenv import load_dotenv
import os

load_dotenv() 
enable_verbose_stdout_logging()
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
client = AsyncOpenAI(
    api_key=GOOGLE_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

agent = Agent(name = "Assistant" ,instructions ="You are a helpful assistant",
              model=OpenAIChatCompletionsModel
              (model="gemini-2.0-flash", 
               openai_client=client),
              ),

def run_stream():
  result = Runner.run_streamed(agent, "Write a haiku about recursion in programming.")
  for event in result.run_stream():
   print(f"\n[rizwan_event]:{event}")
# print(result.final_output)
# print(result)
print(agent)




# from agents import Agent, Runner,OpenAIChatCompletionsModel,RunContextWrapper, enable_verbose_stdout_logging
# from openai import AsyncOpenAI
# from dotenv import load_dotenv
# from typing import Callable, TypeVar, Generic, Union, Awaitable, Optional
# import os
# # import asyncio

# load_dotenv()
# # enable_verbose_stdout_logging() 
# GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
# client = AsyncOpenAI(api_key=GOOGLE_API_KEY, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

# TContext = TypeVar("TContext")
# def dynamic_instruction(
#   context:RunContextWrapper[TContext],
#   agent:Agent[TContext],
# ) -> str:
#     print("🔍 [DEBUG] dynamic_instruction called!")
#     print("📦 Context object:", context)
#     print("🤖 Agent name:", agent.name)
#     return (f"Hello {agent.name}, your job is to assist the user based on context {context}")

# agent = Agent(name = "assitence" ,instructions = dynamic_instruction,
#               model=OpenAIChatCompletionsModel
#               (model="gemini-2.0-flash", 
#                openai_client=client),
#                )


# result = Runner.run_sync(agent, "hy", )
# print(result.final_output)



