from agents import Agent , Runner , RunContextWrapper , OpenAIChatCompletionsModel, function_tool, handoff
from dotenv import load_dotenv
from agents.extensions import handoff_filters
import os
from openai import AsyncOpenAI
import asyncio
load_dotenv()   
# enable_verbose_stdout_logging() 
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
client = AsyncOpenAI(api_key=GOOGLE_API_KEY, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
@function_tool()    
def weather_in_city(city:str)->str:
    return f"The weather in {city} is sunny"

billing_agent = Agent(name ="Billing_agent")
refund_agent = Agent(name ="Refund_agent")

triage_agent = Agent(
    name="Triage agent",
    instructions=(
       
        "Help the user with their questions."
        "If they ask about Billing, handoff to the Billing agent."
        "If they ask about refunds, handoff to the refund agent."
    ),
    handoffs=[billing_agent, refund_agent,
              handoff(agent= refund_agent,
                      tool_name_override="refund_order",
                      tool_description_override ="handles a refund request",
                      is_enabled = True,
                      
                      # summary Delegation define custom fuction
                      input_filter = handoff_filters.remove_all_tools)],
                      tools=[weather_in_city],
     model=OpenAIChatCompletionsModel(
        model="gemini-2.0-flash", 
        openai_client=client
    ),
)



async def main():
    result = await Runner.run(triage_agent, "I want to refund my order - details order id:2323293, anmount:100, reason : i don't like this order ")
    print(result.final_output)
    print(result.last_agent)
    
if __name__ == "__main__":
    asyncio.run(main())







