import asyncio
from core.browser_engine import browser_session

async def test():
    print("Launching browser with record_video=False...")
    res = await browser_session.start(country="US", record_video=False, headless=True)
    print("Browser ready:", res)
    nav = await browser_session.navigate("https://news.ycombinator.com")
    print("Navigated:", nav["title"])
    text = await browser_session.extract_content("body")
    print("Content preview:", text[:150])
    stop = await browser_session.stop()
    print("Stopped successfully:", stop)

if __name__ == "__main__":
    asyncio.run(test())
