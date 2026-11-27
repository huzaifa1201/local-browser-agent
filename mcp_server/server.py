"""
FastMCP Server for OpenAgent Browser Suite
Exposes standard Model Context Protocol tools for AI agents (Antigravity, Claude, Cursor, etc.)
"""
import asyncio
from typing import Optional

# Support both MCP v2.x (MCPServer) and v1.x (FastMCP)
try:
    from mcp.server.mcpserver import MCPServer as FastMCP
except ImportError:
    from mcp.server.fastmcp import FastMCP

from core.browser_engine import browser_session

# Initialize MCP Server
mcp = FastMCP(
    "openagent-browser",
    instructions="High-performance lightweight browser automation suite with built-in proxy geo-routing and on-demand video recording."
)

@mcp.tool()
async def browser_start(country: str = "US", record_video: bool = True, headless: bool = True) -> str:
    """
    Starts a new Playwright Chromium session with optional country proxy and video recording.
    
    Args:
        country: Country code for proxy routing ('US', 'UK', 'DE', 'JP', or 'direct').
        record_video: Set True to record an HD video of all actions in the background. Set False for high-speed browsing.
        headless: True to run silently without opening a GUI window; False to make the browser visible.
    """
    res = await browser_session.start(country=country, record_video=record_video, headless=headless)
    video_msg = "Video recording ENABLED" if record_video else "Video recording DISABLED"
    return f"Browser started successfully ({res['country']} proxy, {video_msg}, headless={headless})."

@mcp.tool()
async def browser_navigate(url: str) -> str:
    """
    Navigates the browser to the specified URL.
    
    Args:
        url: Full destination URL (e.g., 'https://example.com/pricing').
    """
    res = await browser_session.navigate(url)
    snapshot = res.get('snapshot_path', 'N/A')
    return (
        f"Navigated to '{res['url']}' (HTTP {res['status']}, Title: '{res['title']}', Elapsed: {res['elapsed_ms']}ms).\n"
        f"Visual Snapshot: {snapshot}"
    )

@mcp.tool()
async def browser_extract(selector: str = "body", mode: str = "text") -> str:
    """
    Extracts text, markdown, or HTML from the current page or a specific CSS selector.
    
    Args:
        selector: CSS selector (e.g. 'body', 'table', '#pricing-grid', 'article').
        mode: 'text' or 'html'.
    """
    content = await browser_session.extract_content(selector=selector, mode=mode)
    return content

@mcp.tool()
async def browser_act(action: str, selector: str, text: Optional[str] = None) -> str:
    """
    Performs interactive actions on page elements: click, type, press, scroll.
    
    Args:
        action: One of 'click', 'type', 'press', 'scroll'.
        selector: Target CSS selector (e.g., 'button#submit', 'input[type=email]').
        text: Text to type (required for 'type' or key for 'press').
    """
    return await browser_session.interact(action=action, selector=selector, text=text)

@mcp.tool()
async def browser_screenshot(name: str = "screenshot") -> str:
    """
    Captures a screenshot of the current page and saves it to disk.
    
    Args:
        name: Base filename.
    """
    path = await browser_session.screenshot(name=name)
    return f"Screenshot saved to: {path}"

@mcp.tool()
async def browser_narrate(text: str, voice_sample: Optional[str] = None) -> str:
    """
    Generates an AI voice narration of browser actions using cloned voice.
    
    Args:
        text: The text the AI agent should speak.
        voice_sample: Optional path to a 3-10s .wav audio file of the target voice to clone.
    """
    try:
        from core.voice_cloner import voice_cloner
        ref = voice_sample or "my_voice.wav"
        output_file = voice_cloner.clone_voice(text=text, reference_audio=ref)
        return f"Voice narration generated successfully: {output_file}"
    except Exception as e:
        return f"Voice cloning note: {str(e)}"

@mcp.tool()
async def browser_close() -> str:
    """
    Closes the current browser session and finalizes video recording if enabled.
    Returns session duration and the local path to the generated video file.
    """
    res = await browser_session.stop()
    output = f"Session closed.\nDuration: {res['duration_seconds']}s\nVideo Proof Artifact: {res['video_path']}"
    return output

if __name__ == "__main__":
    mcp.run()
