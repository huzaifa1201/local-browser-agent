"""
FastAPI Application & Embedded Web Dashboard Server
Serves the warm-themed Stitch frontend and provides REST/WebSocket APIs for live control.
"""
import os
import asyncio
from pathlib import Path
from typing import Optional, List
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel

from core.browser_engine import browser_session
from core.proxy_manager import socks5_pool, auto_proxy_pool
from core.video_recorder import video_store, RECORDINGS_DIR

SNAPSHOTS_DIR = RECORDINGS_DIR / "snapshots"

app = FastAPI(title="OpenAgent Browser Suite", version="1.0.0")

@app.on_event("startup")
async def startup_event():
    # Silently hunt for free live proxies on server startup in background
    asyncio.create_task(auto_proxy_pool.refresh_pool())

STATIC_DIR = Path("static")
STATIC_DIR.mkdir(parents=True, exist_ok=True)

class TaskRequest(BaseModel):
    task: str
    url: Optional[str] = "https://news.ycombinator.com"
    country: str = "US"
    record_video: bool = True
    headless: bool = True

class ToggleProxyRequest(BaseModel):
    country_code: str
    enabled: bool

@app.get("/api/status")
async def get_status():
    return {
        "engine": "Playwright Chromium (v128)",
        "mcp_status": "Ready",
        "active_session": browser_session.page is not None,
        "is_recording": browser_session.is_recording,
        "current_url": browser_session.last_url,
        "current_country": browser_session.current_country
    }

@app.get("/api/logs")
async def get_logs():
    return {"logs": browser_session.execution_logs}

@app.get("/api/proxies")
async def get_proxies():
    return auto_proxy_pool.list_proxies_for_dashboard()

@app.post("/api/proxies/refresh")
async def refresh_proxies():
    count = await auto_proxy_pool.refresh_pool()
    return {"live_count": count, "proxies": auto_proxy_pool.list_proxies_for_dashboard()}

@app.post("/api/proxies/toggle")
async def toggle_proxy(req: ToggleProxyRequest):
    return {"success": True, "proxies": socks5_pool.list_proxies_for_dashboard()}

@app.post("/api/proxies/test")
async def test_proxies():
    count = await socks5_pool.refresh_pool(sample_size=30)
    return {"success": True, "live_count": count, "proxies": socks5_pool.list_proxies_for_dashboard()}

@app.get("/api/snapshot/latest")
async def get_latest_snapshot():
    if browser_session.latest_snapshot and Path(browser_session.latest_snapshot).exists():
        return FileResponse(path=browser_session.latest_snapshot, media_type="image/png")
    # Return most recent snapshot in directory if any
    all_snaps = sorted(SNAPSHOTS_DIR.glob("*.png"), key=lambda p: p.stat().st_mtime, reverse=True)
    if all_snaps:
        return FileResponse(path=str(all_snaps[0]), media_type="image/png")
    raise HTTPException(status_code=404, detail="No snapshot captured yet")

@app.get("/api/videos")
async def get_videos():
    return [v.model_dump() for v in video_store.list_recordings()]

@app.get("/api/videos/download/{filename}")
async def download_video(filename: str):
    file_path = RECORDINGS_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Recording not found")
    return FileResponse(path=str(file_path), filename=filename, media_type="video/webm")

@app.post("/api/run-task")
async def run_task(req: TaskRequest):
    """
    Executes a complete browser automation loop with proxy & video recording.
    """
    try:
        # Step 1: Start Browser
        await browser_session.start(
            country=req.country,
            record_video=req.record_video,
            headless=req.headless
        )

        # Step 2: Navigate
        target_url = req.url or "https://news.ycombinator.com"
        nav_res = await browser_session.navigate(target_url)

        # Step 3: Extract Data
        extracted = await browser_session.extract_content(selector="body", mode="text")

        # Step 4: Stop & Finalize Video
        stop_res = await browser_session.stop()

        return {
            "success": True,
            "task": req.task,
            "target_url": target_url,
            "page_title": nav_res["title"],
            "elapsed_ms": nav_res["elapsed_ms"],
            "extracted_preview": extracted[:800],
            "video_path": stop_res["video_path"],
            "duration_seconds": stop_res["duration_seconds"],
            "logs": browser_session.execution_logs
        }
    except Exception as e:
        await browser_session.stop()
        raise HTTPException(status_code=500, detail=str(e))

# Mount static / React build files and serve main dashboard
DASHBOARD_DIST = Path("dashboard/dist")
STATIC_DIR = Path("static")

if (DASHBOARD_DIST / "assets").exists():
    app.mount("/assets", StaticFiles(directory=str(DASHBOARD_DIST / "assets")), name="assets")
elif STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def serve_index():
    react_index = DASHBOARD_DIST / "index.html"
    if react_index.exists():
        return HTMLResponse(content=react_index.read_text(encoding="utf-8"))
    static_index = STATIC_DIR / "index.html"
    if static_index.exists():
        return HTMLResponse(content=static_index.read_text(encoding="utf-8"))
    return HTMLResponse("<h2>OpenAgent Dashboard: index.html not found. Run 'npm run build' inside dashboard/</h2>")
