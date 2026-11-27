import asyncio
import time
from playwright.async_api import async_playwright
from core.proxy_manager import auto_proxy_pool

async def test_toolxz():
    print("▶ 1. Getting verified live proxy from pool...")
    # Refresh/get proxy from pool
    if not auto_proxy_pool.live_pool:
        await auto_proxy_pool.refresh_pool(target_count=5)
    
    proxy_config = auto_proxy_pool.get_live_proxy_config()
    print(f"   Using Proxy Config: {proxy_config if proxy_config else 'Direct connection (fallback)'}")

    print("\n▶ 2. Launching Chromium session...")
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            channel="chrome",
            headless=True,
            proxy=proxy_config,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox"
            ]
        )

        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        print("\n▶ 3. Navigating to https://toolxz.com...")
        start = time.perf_counter()
        try:
            response = await page.goto("https://toolxz.com", timeout=25000, wait_until="domcontentloaded")
            elapsed = round(time.perf_counter() - start, 2)
            status_code = response.status if response else "Unknown"
            title = await page.title()

            print(f"   [SUCCESS] Loaded in {elapsed}s")
            print(f"   HTTP Status: {status_code}")
            print(f"   Page Title: '{title}'")

            # Check if Cloudflare or bot challenge appeared
            body_text = await page.inner_text("body")
            if "cf-turnstile" in body_text or "Just a moment..." in title or "Verify you are human" in body_text:
                print("   [NOTICE] Cloudflare Turnstile / Bot Verification Challenge detected on target site.")
            else:
                print(f"   Page Content Preview: {body_text[:200].strip()}...")

            screenshot_path = "storage/recordings/toolxz_check.png"
            await page.screenshot(path=screenshot_path)
            print(f"   Screenshot saved: {screenshot_path}")

        except Exception as e:
            print(f"   [ERROR] Failed to load toolxz.com: {e}")
        finally:
            await context.close()
            await browser.close()

if __name__ == "__main__":
    asyncio.run(test_toolxz())
