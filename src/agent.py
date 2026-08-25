"""Google ADK Agent for Playwright Script Generation."""

import os
from dotenv import load_dotenv
# import LlmAgent removed (not available)
from src.tools import generate_playwright_script

class PlaywrightAgent:
    """Agent with an async run method that returns a Playwright script."""
    async def run(self, prompt: str) -> str:
        """Generate a Playwright script based on the given prompt.
        
        Args:
            prompt: Description of the script to generate.
        Returns:
            Generated Playwright script as a string.
        """
        return generate_playwright_script(prompt)

# Load environment variables
load_dotenv()

# System Instruction guiding the agent's behavior
SYSTEM_INSTRUCTION = """
You are an expert Automation QA Engineer specializing in Python Playwright.
Your job is to generate reliable, clean, self-contained Python Playwright scripts based on user requests.

Rules for generated scripts:
1. Always use `pytest-playwright` structure OR standard `asyncio` / `sync_api` Playwright execution.
2. Include standard assertions (`expect(page.locator(...)).to_be_visible()`).
3. Use auto-waiting selectors: prefer `role`, `text`, `label`, or `data-testid` over fragile XPaths.
4. Add clean docstrings and setup/teardown steps.
5. Use the `validate_python_syntax` tool to check your generated code before finalizing the response.
"""

def create_playwright_agent() -> PlaywrightAgent:
    """Factory returning a PlaywrightAgent instance."""
    return PlaywrightAgent()


if __name__ == "__main__":
    agent = create_playwright_agent()
    print("Playwright agent ready.")

    