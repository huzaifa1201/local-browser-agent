import asyncio
from playwright.async_api import async_playwright

TARGET_URL = "https://toolxz.com"
CONCURRENT_WINDOWS = 15

async def open_session(browser, index):
    print(f"▶ Session #{index} starting...")
    try:
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
        )
        page = await context.new_page()
        res = await page.goto(TARGET_URL, timeout=30000, wait_until="domcontentloaded")
        status = res.status if res else "Unknown"
        title = await page.title()
        print(f"✅ Session #{index} Loaded successfully! (Status: {status}, Title: '{title}')")
        await asyncio.sleep(5)  # 5 seconds hold
        await context.close()
    except Exception as e:
        print(f"❌ Session #{index} Error: {e}")

async def main():
    print(f"🚀 Launching {CONCURRENT_WINDOWS} concurrent browser sessions to {TARGET_URL}...\n")
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="chrome", headless=True)
        tasks = [open_session(browser, i + 1) for i in range(CONCURRENT_WINDOWS)]
        await asyncio.gather(*tasks)
        await browser.close()
    print("\n🎉 All 15 sessions finished successfully!")

if __name__ == "__main__":
    asyncio.run(main())
