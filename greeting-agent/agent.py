from google.adk.agents import Agent
from dotenv import load_dotenv
load_dotenv()
root_agent = Agent(
    name = "greeting_agent",
    model = "gemini-2.0-flash",
    description="greeting agent",
    instruction="""You are a greeting agent ask the name of the user and greet them """,
    
)