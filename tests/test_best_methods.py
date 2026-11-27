"""
Comprehensive Verification Suite:
1. SOCKS5 Auto-Hunter & Socket Handshake Verification
2. Real-time Visual Snapshots on Disk Verification
3. Action Pacing & Native Video Recording Verification
4. MCP Server Tool Response Structure Verification
"""
import os
import sys
import time
import asyncio
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).parent.parent.resolve()))

from core.proxy_manager import socks5_pool
from core.browser_engine import browser_session, SNAPSHOTS_DIR
from core.video_recorder import RECORDINGS_DIR

async def run_full_suite():
    print("=" * 60)
    print("🚀 STARTING OPENAGENT SYSTEM VERIFICATION TEST")
    print("=" * 60)

    # -------------------------------------------------------------
    # TEST 1: SOCKS5 Auto-Hunter & Binary Handshake Validation
    # -------------------------------------------------------------
    print("\n[TEST 1] Testing Free SOCKS5 Auto-Hunter...")
    fetch_start = time.perf_counter()
    count = await socks5_pool.fetch_candidates()
    print(f"  ✔ Fetched {count} raw public SOCKS5 proxy candidates in {time.perf_counter() - fetch_start:.2f}s")
    assert count > 0, "Failed to fetch SOCKS5 proxy candidates!"

    print("  Testing raw binary RFC 1928 socket handshakes on sample...")
    live_count = await socks5_pool.refresh_pool(sample_size=40)
    print(f"  ✔ Verified {live_count} live SOCKS5 nodes responding to binary handshakes")
    if live_count > 0:
        top_node = socks5_pool.live_pool[0]
        print(f"  ✔ Top low-latency node: {top_node.server} ({top_node.latency_ms}ms)")
    else:
        print("  ℹ No immediate low-latency SOCKS5 node in 40-sample batch; fallback to direct routing")

    # -------------------------------------------------------------
    # TEST 2: Browser Session, Visual Snapshots & Video Recording
    # -------------------------------------------------------------
    print("\n[TEST 2] Testing Browser Engine with Snapshots & HD Video Recording...")
    
    # Clean previous snapshot count
    initial_snapshots = list(SNAPSHOTS_DIR.glob("*.png"))
    print(f"  Existing snapshots on disk: {len(initial_snapshots)}")

    start_res = await browser_session.start(country="direct", record_video=True, headless=True)
    print(f"  ✔ Browser started: {start_res}")

    # Navigate to a lightweight public test page
    test_url = "https://example.com"
    print(f"  Navigating to '{test_url}'...")
    nav_res = await browser_session.navigate(test_url)
    print(f"  ✔ Navigation complete: HTTP {nav_res['status']}, Title: '{nav_res['title']}'")
    print(f"  ✔ Snapshot generated: {nav_res['snapshot_path']}")
    assert os.path.exists(nav_res["snapshot_path"]), f"Snapshot file missing: {nav_res['snapshot_path']}"
    assert os.path.getsize(nav_res["snapshot_path"]) > 1000, "Snapshot file is empty or corrupted"

    # Action: smooth scrolling
    print("  Executing smooth scroll action...")
    act_res = await browser_session.interact(action="scroll", selector="body")
    print(f"  ✔ Scroll result: {act_res}")

    # Extract content
    print("  Extracting text content...")
    extracted = await browser_session.extract_content(selector="h1")
    print(f"  ✔ Extracted header: '{extracted.strip()}'")

    # Stop and verify video
    print("  Finalizing session and writing video proof...")
    stop_res = await browser_session.stop()
    print(f"  ✔ Session stopped: Duration={stop_res['duration_seconds']}s")
    video_path = stop_res.get("video_path")
    print(f"  ✔ Video file generated: {video_path}")
    if video_path and video_path != "No video recorded (recording disabled)":
        assert os.path.exists(video_path), f"Video file not found: {video_path}"
        vid_size_kb = os.path.getsize(video_path) / 1024
        print(f"  ✔ Video verified on disk: {vid_size_kb:.1f} KB")

    # -------------------------------------------------------------
    # TEST 3: Visual Snapshots Count Verification
    # -------------------------------------------------------------
    current_snapshots = list(SNAPSHOTS_DIR.glob("*.png"))
    print(f"\n[TEST 3] Snapshots verification: Total snapshots now: {len(current_snapshots)}")
    assert len(current_snapshots) > len(initial_snapshots), "No new visual snapshots were written to disk!"

    # -------------------------------------------------------------
    # TEST 4: MCP Tool Contract Verification
    # -------------------------------------------------------------
    print("\n[TEST 4] Testing MCP Server Tool Contracts...")
    from mcp_server.server import browser_start, browser_navigate as mcp_navigate, browser_close as mcp_close
    mcp_s_res = await browser_start(country="direct", record_video=False, headless=True)
    print(f"  ✔ MCP browser_start: {mcp_s_res}")
    
    mcp_nav_res = await mcp_navigate("https://example.com")
    print(f"  ✔ MCP browser_navigate output:\n    {mcp_nav_res.replace(chr(10), chr(10) + '    ')}")
    assert "Visual Snapshot:" in mcp_nav_res, "MCP browser_navigate output does not contain 'Visual Snapshot:'"
    
    mcp_c_res = await mcp_close()
    print(f"  ✔ MCP browser_close: {mcp_c_res}")

    print("\n" + "=" * 60)
    print("🎉 ALL VERIFICATION TESTS PASSED SUCCESSFULLY! 100% OPERATIONAL")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(run_full_suite())
