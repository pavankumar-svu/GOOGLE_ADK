import warnings,os
warnings.filterwarnings("ignore", category=UserWarning)
from google import genai

from google.adk.agents import LlmAgent, LoopAgent
#import google.generativeai as genai
from google.adk.tools import google_search
from dotenv import load_dotenv
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
#from google.adk.models import GeminiFlash
model = "gemini-2.0-flash"
# genai.configur(api_key=api_key)

from youtube_shorts_agent.util import load_instruction_from_file

# --- Sub Agent 1: Scriptwriter ---
scriptwriter_agent = LlmAgent(
    name="ShortsScriptwriter",
    model=model,
    instruction=load_instruction_from_file(r"C:\Users\ppava\GOOGLE_ADK\youtube_shorts_agent\scriptwriter_instruction.txt"),
    tools=[google_search],
    output_key="generated_script",  # Save result to state
)

# --- Sub Agent 2: Visualizer ---
visualizer_agent = LlmAgent(
    name="ShortsVisualizer",
    model=model,
    instruction=load_instruction_from_file(r"C:\Users\ppava\GOOGLE_ADK\youtube_shorts_agent\visualizer_instruction.txt"),
    description="Generates visual concepts based on a provided script.",
    output_key="visual_concepts",  # Save result to state
)

# --- Sub Agent 3: Formatter ---
# This agent would read both state keys and combine into the final Markdown
formatter_agent = LlmAgent(
    name="ConceptFormatter",
    model=model,
    instruction="""Combine the script from state['generated_script'] and the visual concepts from state['visual_concepts'] into the final Markdown format requested previously (Hook, Script & Visuals table, Visual Notes, CTA).""",
    description="Formats the final Short concept.",
    output_key="final_short_concept",
)


# --- Loop Agent Workflow ---
youtube_shorts_agent = LlmAgent(
    name="youtube_shorts_agent",
    model=model,
    instruction=load_instruction_from_file(r"C:\Users\ppava\GOOGLE_ADK\youtube_shorts_agent\shorts_agent_instruction.txt"),
    description="You are an agent that can write scripts, visuals and format youtube short videos. You have subagents that can do this",
    sub_agents=[scriptwriter_agent, visualizer_agent, formatter_agent],
)

# --- Root Agent for the Runner ---
# The runner will now execute the workflow
root_agent = youtube_shorts_agent
# if __name__ == "__main__":
#     result = root_agent.run("Generate a YouTube short about AI trends in 2025")
#     print("Final Output:")
#     print(result)
# import asyncio

# if __name__ == "__main__":
#     async def main():
#         prompt = "Generate a YouTube short about AI trends in 2025"
#         result = await root_agent.start(prompt)
#         print("\n=== FINAL OUTPUT ===\n")
#         print(result)

#     asyncio.run(main())
