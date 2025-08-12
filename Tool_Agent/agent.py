from google.adk.agents import Agent
from google.adk.tools import google_search
from dotenv import load_dotenv
load_dotenv()

root_agent = Agent(
    name = "Tool_Agent",
    model="gemini-2.0-flash",
    instruction="Tool_agent",
    description=""" You are a google search engine using the tool :-google_search""",
    tools=[google_search],
)