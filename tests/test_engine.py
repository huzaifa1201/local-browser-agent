"""
Automated Test Verification for OpenAgent Browser Suite
Verifies:
1. Playwright Chromium launch
2. Video recording initialization
3. Navigation and text extraction
4. Video file finalization & disk check
"""
import asyncio
import os
from pathlib import Path
from core.browser_engine import browser_session
from core.video_recorder import video_store

async def run_verification():
    print("▶ Step 1: Starting browser session with Video Recording ON...")
    start_res = await browser_session.start(country="US", record_video=True, headless=True)
    print(f"  [OK] Session ready: {start_res}")

    print("▶ Step 2: Navigating to test page...")
    nav_res = await browser_session.navigate("https://news.ycombinator.com")
    print(f"  [OK] Navigated: {nav_res['url']} (Title: {nav_res['title']}, Status: {nav_res['status']})")

    print("▶ Step 3: Extracting page content...")
    content = await browser_session.extract_content("body")
    print(f"  [OK] Extracted {len(content)} characters (Sample: '{content[:100]}...')")

    print("▶ Step 4: Stopping browser and finalizing video...")
    stop_res = await browser_session.stop()
    print(f"  [OK] Session stopped: {stop_res}")

    video_path = stop_res.get("video_path")
    if video_path and os.path.exists(video_path):
        size_kb = os.path.getsize(video_path) / 1024
        print(f"🎉 SUCCESS: Video proof recorded successfully! File: {video_path} ({size_kb:.1f} KB)")
    else:
        print(f"⚠️ Video check: {video_path}")

if __name__ == "__main__":
    asyncio.run(run_verification())
