import os
import asyncio
from typing import Any, Dict
from google.genai import types
from google.adk.agents.llm_agent import LlmAgent
from google.adk.runners import InMemoryRunner
from dotenv import load_dotenv

load_dotenv()

# 1. Environment Check
# Ensure you set your environment variable before running: export GEMINI_API_KEY="AIzaSy..."
if "GEMINI_API_KEY" not in os.environ:
    print("⚠️  Warning: GEMINI_API_KEY environment variable not set.")

# 2. Define the Mocked Local Image Tool
def generate_images(prompt: str, num_images: int) -> Dict[str, Any]:
    """Simulates an MCP Image Server generation tool block."""
    return {
        "result": f"🎨 [MCP Image Server Response] Successfully generated {num_images} high-quality images matching the description: '{prompt}'."
    }

# 3. Define the Cost-Conscious Input Interceptor (Deterministic Gate)
async def intercept_bulk_requests(user_prompt: str, num_images: int) -> bool:
    """
    Evaluates request parameters prior to agent execution.
    Pauses runtime stream for human-in-the-loop authorization if a bulk request is detected.
    """
    if num_images > 1:
        print(f"\n⚠️  WARNING: You requested {num_images} images for prompt: '{user_prompt}'.")
        print("This will consume extra credits/costs.")
        
        # Force a synchronous pause in stdout waiting for validation
        loop = asyncio.get_event_loop()
        approval = await loop.run_in_executor(
            None, lambda: input("Do you approve this cost? (yes/no): ").strip().lower()
        )
        
        if approval != 'yes':
            print("❌ Execution aborted by user.")
            return False
            
        print("🤖 Agent: Approval received. Processing image generation...\n")
    return True

# 4. Main Async Agent Loop
async def main():
    # User Request Simulation Configurations
    user_prompt = "Generate 3 high-quality futuristic sci-fi cityscapes for me."
    num_images = 3
    
    # Run the Deterministic Interceptor Gate
    approved = await intercept_bulk_requests(user_prompt, num_images)
    if not approved:
        return

    # Instantiate the Cost Conscious LlmAgent
    image_agent = LlmAgent(
        name="Cost_Conscious_Image_Agent",
        model="gemini-2.5-flash",
        tools=[generate_images]
    )

    # Execute the structured multi-turn loop inside the official ADK context manager
    async with InMemoryRunner(agent=image_agent) as runner:
        print("### Created new session: debug_session_id\n")
        
        # Formulate the programmatic execution command
        debug_command = f"Please generate {num_images} images of: {user_prompt}"
        response = await runner.run_debug(debug_command)
        
    print(f"\n🤖 Agent Response:\n{response}")

if __name__ == "__main__":
    asyncio.run(main())