import asyncio
import os
from mcp_server.server import (
    browser_start,
    browser_navigate,
    browser_act,
    browser_extract,
    browser_screenshot,
    browser_close
)

async def main():
    print("▶ 1. Starting Browser with 60FPS flags & video recording...")
    await browser_start(country="US", record_video=True, headless=True)

    print("\n▶ 2. Navigating to Wikipedia Main Page...")
    await browser_navigate("https://en.wikipedia.org/wiki/Main_Page")
    await asyncio.sleep(1)

    print("\n▶ 3. Smooth human typing: 'Artificial intelligence'...")
    await browser_act(action="type", selector="input[name='search']", text="Artificial intelligence")

    print("\n▶ 4. Pressing Enter to search...")
    await browser_act(action="press", selector="input[name='search']", text="Enter")
    await asyncio.sleep(2.5)

    print("\n▶ 5. Smooth animated scroll pass 1...")
    await browser_act(action="scroll", selector="body")

    print("\n▶ 6. Smooth animated scroll pass 2...")
    await browser_act(action="scroll", selector="body")

    print("\n▶ 7. Capturing final screenshot...")
    await browser_screenshot("wikipedia_ai_article")

    print("\n▶ 8. Finalizing video recording...")
    res_close = await browser_close()
    print("Session Closed:\n", res_close)

if __name__ == "__main__":
    asyncio.run(main())
