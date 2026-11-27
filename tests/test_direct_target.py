import asyncio
from playwright.async_api import async_playwright

async def test():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", headless=True)
        page = await b.new_page()
        print("Navigating directly to https://toolxz.com...")
        res = await page.goto("https://toolxz.com", timeout=20000)
        title = await page.title()
        print(f"Direct Load Status: {res.status} | Title: '{title}'")
        await page.screenshot(path="storage/recordings/toolxz_direct.png")
        print("Screenshot saved to storage/recordings/toolxz_direct.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(test())
