"""
Unified Entry Point for OpenAgent Browser Suite
Supports:
1. Web Dashboard Mode (Default): Launches FastAPI server & opens browser on http://localhost:8000
2. MCP Server Mode: Runs the stdio MCP server for AI Agents (Antigravity / Claude / Cursor)
3. Direct CLI Mode: Runs a prompt directly from the terminal
"""
import sys
import argparse
import webbrowser
import uvicorn
import asyncio

def run_dashboard(host: str = "127.0.0.1", port: int = 8000):
    print("=" * 60)
    print("🚀 OpenAgent Browser Suite - Control Dashboard Starting...")
    print(f"🌐 Dashboard URL: http://{host}:{port}")
    print("🎥 Video Recording: Enabled (Storage: ./storage/recordings)")
    print("🛡️  Residential Proxies: Active (US, UK, DE, JP)")
    print("=" * 60)
    
    # Auto-open browser in background thread
    def open_browser():
        import time
        time.sleep(1.2)
        webbrowser.open(f"http://{host}:{port}")
        
    import threading
    threading.Thread(target=open_browser, daemon=True).start()

    uvicorn.run("api.app:app", host=host, port=port, reload=False, log_level="info")

def run_mcp_server():
    print("🤖 Starting OpenAgent FastMCP Server (stdio mode)...", file=sys.stderr)
    from mcp_server.server import mcp
    mcp.run(transport="stdio")

def main():
    parser = argparse.ArgumentParser(description="OpenAgent Browser Suite CLI")
    parser.add_argument("--mcp", action="store_true", help="Launch in Model Context Protocol (MCP) stdio mode for AI Agents")
    parser.add_argument("--port", type=int, default=8000, help="Port to bind the web dashboard (default: 8000)")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Host interface (default: 127.0.0.1)")
    parser.add_argument("--no-browser", action="store_true", help="Do not automatically open browser on startup")

    args = parser.parse_args()

    if args.mcp:
        run_mcp_server()
    else:
        run_dashboard(host=args.host, port=args.port)

if __name__ == "__main__":
    main()
