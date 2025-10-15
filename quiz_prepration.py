from agents import Agent, Runner, RunContextWrapper, OpenAIChatCompletionsModel
from openai import AsyncOpenAI
from dotenv import load_dotenv
from dataclasses import dataclass
import os

load_dotenv()
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
client = AsyncOpenAI(api_key=GOOGLE_API_KEY, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

# class 
# dataclass , class, pydantic class, TypeClass 
@dataclass
class User:
    name: str
    phone: int
    current_conversation: list = None
    
    def __post_init__(self):
        if self.current_conversation is None:
            self.current_conversation = []
    
    def get_memory(self):
        return f"User {self.name} has a phone number {self.phone}"
  
    def update_memory(self, memory: str):
        self.memory = memory
    
    def update_conversation(self, message: str):
        self.current_conversation.append(message)
    
    def get_conversation(self):
        return self.current_conversation


def get_system_prompt(ctx: RunContextWrapper[User], start_agent: Agent):
    print("\n[context]", ctx.context)
    print("\n[start_agent]", start_agent)
    
    # Update memory and conversation
    memory_text = f"User {ctx.context.name} has a phone number {ctx.context.phone}"
    ctx.context.update_memory(memory_text)
    ctx.context.update_conversation(memory_text)
    
    #Db call
    return f"you are a helpful assistant that can answer questions and help with task."

agent = Agent(
    name="assistant",
    instructions=get_system_prompt,
    model=OpenAIChatCompletionsModel(
        model="gemini-2.0-flash", 
        openai_client=client
    ),
)
user_1 = User(name="Riwzan", phone=1234567890)

result = Runner.run_sync(agent, "hy", context=user_1)
print("\n[result.final_output]")
print(result.final_output)
# print(agent)
print("\n[user_1.get_memory]", user_1.get_memory())
print("\n[user_1.get_conversation]", user_1.get_conversation())
    


    

    