"""
Browser Engine Module
Wraps Playwright Chromium with stealth configs, proxy support, and native video recording.
"""
import os
import time
import asyncio
from typing import Optional, Dict, Any
from playwright.async_api import async_playwright, Browser, BrowserContext, Page
from core.proxy_manager import socks5_pool
from core.video_recorder import video_store, RECORDINGS_DIR

SNAPSHOTS_DIR = RECORDINGS_DIR / "snapshots"
SNAPSHOTS_DIR.mkdir(parents=True, exist_ok=True)

class BrowserSession:
    def __init__(self):
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self.current_country: str = "US"
        self.is_recording: bool = False
        self.start_time: float = 0.0
        self.last_url: str = "about:blank"
        self.execution_logs: list[str] = []
        self.latest_snapshot: Optional[str] = None
        self.step_count: int = 0

    async def capture_snapshot(self, tag: str = "action") -> str:
        """Captures real-time visual snapshot of current browser state."""
        if not self.page:
            return ""
        self.step_count += 1
        filename = f"step_{self.step_count:02d}_{tag}_{int(time.time())}.png"
        target_path = SNAPSHOTS_DIR / filename
        try:
            await self.page.screenshot(path=str(target_path), timeout=6000)
            self.latest_snapshot = str(target_path.resolve())
            return self.latest_snapshot
        except Exception as e:
            self.execution_logs.append(f"Snapshot capture warning: {e}")
            return ""

    async def start(self, country: str = "US", record_video: bool = True, headless: bool = True) -> Dict[str, Any]:
        """Launches Chromium with optional SOCKS5 proxy and video recording."""
        if self.page and not self.page.is_closed():
            await self.stop()

        self.playwright = await async_playwright().start()
        self.current_country = country
        self.is_recording = record_video
        self.start_time = time.time()
        self.execution_logs = []
        self.step_count = 0

        # Automatic Free SOCKS5 Proxy Routing
        proxy_config = None
        if country and country.lower() != "direct":
            proxy_config = socks5_pool.get_live_proxy_config()
            if proxy_config:
                self.execution_logs.append(f"Auto-Assigned Live SOCKS5 Node: {proxy_config.get('server')}")
            else:
                self.execution_logs.append("Direct Connection (no live SOCKS5 node available)")
        else:
            self.execution_logs.append("Direct Connection explicitly requested")

        # Launch Browser with Stealth Flags & Smart Fallback
        launch_kwargs = {
            "headless": headless,
            "proxy": proxy_config,
            "slow_mo": 10 if record_video else 0, # Gentle 10ms pacing without query timeouts
            "args": [
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-infobars"
            ]
        }

        # Try system-installed Chrome or Edge first for instant startup
        for channel in ["chrome", "msedge", None]:
            try:
                kwargs = launch_kwargs.copy()
                if channel:
                    kwargs["channel"] = channel
                self.browser = await self.playwright.chromium.launch(**kwargs)
                self.execution_logs.append(f"Browser launched successfully using: {channel or 'playwright-chromium'}")
                break
            except Exception as e:
                self.execution_logs.append(f"Channel {channel} launch skipped: {e}")
                continue

        if not self.browser:
            raise RuntimeError("Failed to launch any browser channel (chrome, msedge, chromium).")

        # Context Options (Video Recording & Locale)
        context_opts: Dict[str, Any] = {
            "viewport": {"width": 1280, "height": 800},
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
            "locale": "en-US" if country == "US" else "en-GB"
        }

        if record_video:
            context_opts["record_video_dir"] = str(RECORDINGS_DIR.resolve())
            context_opts["record_video_size"] = {"width": 1280, "height": 800}
            self.execution_logs.append("Native Video Recording: ENABLED (1280x800 @60fps)")
        else:
            self.execution_logs.append("Video Recording: DISABLED (High-Speed Execution)")

        self.context = await self.browser.new_context(**context_opts)
        self.page = await self.context.new_page()
        self.execution_logs.append("Browser Page Initialized.")

        return {
            "status": "ready",
            "country": country,
            "recording": record_video,
            "headless": headless
        }

    async def navigate(self, url: str) -> Dict[str, Any]:
        if not self.page:
            await self.start(self.current_country, self.is_recording)

        self.execution_logs.append(f"Navigating to {url}...")
        start = time.perf_counter()
        try:
            response = await self.page.goto(url, wait_until="domcontentloaded", timeout=25000)
            elapsed_ms = int((time.perf_counter() - start) * 1000)
            self.last_url = url
            status_code = response.status if response else 200
            title = await self.page.title()
            self.execution_logs.append(f"HTTP {status_code} • DOM loaded in {elapsed_ms}ms")
        except Exception as e:
            elapsed_ms = int((time.perf_counter() - start) * 1000)
            status_code = 504
            title = f"Navigation Error: {str(e)}"
            self.execution_logs.append(f"Navigation warning: {str(e)} ({elapsed_ms}ms)")

        snapshot_path = await self.capture_snapshot("navigate")

        return {
            "url": url,
            "status": status_code,
            "title": title,
            "elapsed_ms": elapsed_ms,
            "snapshot_path": snapshot_path
        }

    async def extract_content(self, selector: str = "body", mode: str = "text") -> str:
        if not self.page:
            return "Error: No active browser page."

        self.execution_logs.append(f"Extracting content from '{selector}' (mode: {mode})...")
        try:
            locator = self.page.locator(selector).first
            if mode == "html":
                content = await locator.inner_html(timeout=5000)
            else:
                content = await locator.inner_text(timeout=5000)
            
            self.execution_logs.append(f"Extracted {len(content)} characters successfully.")
            return content[:5000] # Cap output for concise context
        except Exception as e:
            err = f"Extraction failed: {str(e)}"
            self.execution_logs.append(err)
            return err

    async def interact(self, action: str, selector: str, text: Optional[str] = None) -> str:
        if not self.page:
            return "Error: No active browser page."

        self.execution_logs.append(f"Simulating {action} on '{selector}'...")
        try:
            if action == "click":
                # Smooth locator click with gentle animation
                await self.page.click(selector, timeout=8000)
                await asyncio.sleep(0.3)
            elif action == "type":
                # Natural human-like character typing (60ms between keystrokes)
                await self.page.focus(selector)
                await self.page.keyboard.type(text or "", delay=65)
                await asyncio.sleep(0.2)
            elif action == "press":
                await asyncio.sleep(0.2)
                await self.page.keyboard.press(text or "Enter")
                await asyncio.sleep(0.5)
            elif action == "scroll":
                # Buttery smooth incremental scrolling (generates 25 distinct frames over 1s)
                for _ in range(25):
                    await self.page.evaluate("window.scrollBy(0, 24)")
                    await asyncio.sleep(0.04)
            
            snapshot_path = await self.capture_snapshot(action)
            self.execution_logs.append(f"Action '{action}' executed successfully.")
            return f"Action '{action}' performed on '{selector}'. | Visual Snapshot: {snapshot_path}"
        except Exception as e:
            err = f"Action failed: {str(e)}"
            self.execution_logs.append(err)
            return err

    async def screenshot(self, name: str = "screenshot") -> str:
        if not self.page:
            return "Error: No active browser page."

        path = RECORDINGS_DIR / f"{name}_{int(time.time())}.png"
        await self.page.screenshot(path=str(path), full_page=False)
        self.execution_logs.append(f"Screenshot saved to {path.name}")
        return str(path.resolve())

    async def stop(self) -> Dict[str, Any]:
        """Closes context and finalizes video recording."""
        video_path = None
        duration = round(time.time() - self.start_time, 1)

        if self.page and self.is_recording:
            try:
                # Give a 1s smooth buffer so the last frames are captured cleanly
                await asyncio.sleep(1.0)
                video = self.page.video
                await self.context.close()
                if video:
                    video_path = await video.path()
            except Exception as e:
                self.execution_logs.append(f"Error finalizing video: {e}")

        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

        self.page = None
        self.context = None
        self.browser = None
        self.playwright = None

        return {
            "status": "stopped",
            "duration_seconds": duration,
            "video_path": video_path or "No video recorded (recording disabled)",
            "last_url": self.last_url
        }

browser_session = BrowserSession()
