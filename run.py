import asyncio
from src.agent import create_playwright_agent

async def main():
    agent = create_playwright_agent()
    prompt = "Write a Playwright test script to open https://google.com, search item agents and verify the result  on the new page."

    response = await agent.run(prompt)
    print(response)

if __name__ == "__main__":
    asyncio.run(main())
