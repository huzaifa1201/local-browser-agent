# ⚡ OpenAgent Browser Suite (OABS)

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Chromium-45ba4b.svg)](https://playwright.dev/)
[![FastMCP](https://img.shields.io/badge/MCP-2.x%20Ready-FF5C00.svg)](https://modelcontextprotocol.io/)
[![React 18](https://img.shields.io/badge/Dashboard-React%2018%20%2B%20Tailwind-61dafb.svg)](https://react.dev/)
[![Zero Cloud Cost](https://img.shields.io/badge/Cloud%20Cost-%240%20(100%25%20Local)-brightgreen.svg)]()

**The 100% Local, Lightweight Open-Source Browser Automation, Proof-of-Action Video Recording & Voice-Enabled AI Agent Suite.**

[Quick Start](#-quick-start) • [How to Use](#-how-users-can-use-this-tool) • [Features](#-key-features) • [MCP Agent Setup](#-connecting-to-ai-agents-mcp) • [Voice Cloning](#-voice-cloning-integration) • [Architecture](#-architecture)

</div>

---

## 🌟 What is OpenAgent Browser Suite?

**OpenAgent Browser Suite (OABS)** is a production-grade, privacy-first browser automation engine engineered specifically for **AI Agents** (such as Claude Desktop, Cursor, Antigravity, and AutoGPT) as well as developers building automated web workflows.

Traditional browser automation tools are either cloud-dependent (costing \$50–\$200/month), heavy on RAM, or lack human-verifiable feedback. OABS solves this by running **100% locally on your machine for \$0**, providing:
1. **Real-Time Visual Snapshots:** Instant PNG snapshots captured after every action, giving AI agents and users continuous eyes on what the browser sees in chat.
2. **Native 60fps HD Video Proof:** Crisp video recordings (`.webm`) of entire browsing sessions for compliance, verification, and auditing.
3. **Free SOCKS5 Proxy Auto-Hunter:** Built-in engine that scrapes 7,000+ public SOCKS5 proxies and performs ultra-fast binary RFC 1928 socket handshakes (`\x05\x01\x00` $\rightarrow$ `\x05\x00`) to route traffic through verified low-latency nodes at zero cost.
4. **Standard Model Context Protocol (MCP 2.x):** Plugs directly into any MCP-compliant AI client with zero extra coding.
5. **Modern Web Dashboard:** A warm cream (`#FAF6EF`) and tangerine orange (`#FF5C00`) control center built with React 18, TypeScript, and Tailwind CSS.
6. **Voice Cloning Ready:** Includes direct setup and code recipes for state-of-the-art open-source voice cloning (F5-TTS and Coqui XTTS-v2) for voice narration.

---

## 🎯 How Users Can Use This Tool

There are **three flexible ways** to use OpenAgent Browser Suite depending on your workflow:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        HOW USERS CAN USE OABS                          │
├──────────────────────┬──────────────────────────┬──────────────────────┤
│  1. Web Dashboard    │   2. AI Agent (MCP)      │  3. Python Script    │
│  Interactive GUI     │   Claude / Cursor / AGY  │  Direct Automation   │
│  http://localhost:8000│   Stdio Tools Control    │  from core import ...│
└──────────────────────┴──────────────────────────┴──────────────────────┘
```

### Mode 1: Interactive Web Dashboard (No Code Required)
* Open `http://localhost:8000` in your browser.
* Enter a target URL, select proxy preferences (Direct or SOCKS5 Auto-Rotate), and toggle HD video recording.
* Watch real-time logs, view live browser state, and download recorded video artifacts directly from the built-in media gallery.

### Mode 2: As an AI Agent Tool via MCP (Recommended for Agentic Workflows)
* Connect OABS to **Claude Desktop**, **Cursor IDE**, or **Antigravity**.
* Simply prompt your agent: *"Go to example.com, search for AI news, extract the top 3 articles, and save a video proof."*
* The agent automatically calls `browser_start`, `browser_navigate`, `browser_act`, and `browser_close`, receiving instant visual snapshot paths in chat after every step.

### Mode 3: In Custom Python Scripts & Scrapers
* Import `browser_session` directly into your existing Python applications, scrapers, or testing pipelines with human typing delays (`delay=65ms`) and smooth animated scrolling.

---

## ✨ Key Features

- **⚡ Lightweight & Resource Friendly:** Baseline RAM footprint under 150MB. Auto-detects system-installed Chrome or Edge to avoid downloading separate multi-hundred MB binaries.
- **📸 Step-by-Step Visual Snapshots:** Automatically writes action snapshots to `storage/recordings/snapshots/` so agents and users always have real-time visual proof of browser state.
- **🎥 60fps Native HD Video Recording:** Unthrottled rendering flags ensure continuous, smooth video capture without frame drops.
- **🛡️ Free SOCKS5 Proxy Auto-Hunter:** Automatically crawls 7,000+ public SOCKS5 proxies, validates socket handshakes in under 100ms per node, and assigns low-latency nodes.
- **🤖 Built-in FastMCP Server:** Exposes standard Model Context Protocol tools compatible with both MCP 1.x and 2.x specifications.
- **🎨 Warm "FreeModels.Pro" UI:** Designed with an eye-friendly warm cream and tangerine palette, responsive tab navigation, and built-in video player.
- **🎙️ Zero-Shot Voice Narration:** Ready-to-use recipes for F5-TTS and XTTS-v2 to narrate automated actions with your own voice.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    subgraph Clients ["Client Layer"]
        User([User / Browser])
        Claude([Claude Desktop / Cursor])
        PythonApp([Custom Python Scripts])
    end

    subgraph Interface ["Interface Layer"]
        Dashboard[React 18 Dashboard :8000]
        MCPServer[FastMCP Server stdio]
        FastAPI[FastAPI REST API]
    end

    subgraph CoreEngine ["OABS Local Core Engine"]
        SessionMgr[Browser Session Controller]
        ProxyHunter[SOCKS5 Auto-Hunter & RFC 1928 Handshake Validator]
        Playwright[Playwright Chromium with Anti-Bot Stealth]
        SnapshotMgr[Visual Snapshot Generator]
        VideoStore[60fps Native Video Recorder]
    end

    subgraph Storage ["Local Storage (100% Private)"]
        SnapshotsDir[storage/recordings/snapshots/*.png]
        VideosDir[storage/recordings/*.webm]
    end

    User --> Dashboard
    Claude --> MCPServer
    PythonApp --> SessionMgr
    Dashboard --> FastAPI
    FastAPI --> SessionMgr
    MCPServer --> SessionMgr

    SessionMgr --> ProxyHunter
    SessionMgr --> Playwright
    Playwright --> SnapshotMgr
    Playwright --> VideoStore

    SnapshotMgr --> SnapshotsDir
    VideoStore --> VideosDir
    SnapshotsDir --> MCPServer
    VideosDir --> Dashboard
```

---

## 📋 Prerequisites & System Requirements

* **Operating System:** Windows 10/11, macOS (Intel/Apple Silicon), or Linux (Ubuntu 20.04+)
* **Python:** 3.10, 3.11, 3.12, or 3.13 (64-bit)
* **Node.js:** v18+ and npm (only needed if building dashboard from source)
* **Web Browser:** Google Chrome or Microsoft Edge (already installed on most PCs; automatically detected)
* **RAM:** Minimum 4GB (8GB+ recommended)

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/openagent-browser.git
cd openagent-browser
```

### 2. Create and Activate Virtual Environment
```bash
# Windows (PowerShell):
python -m venv .venv
.\.venv\Scripts\activate

# Linux / macOS:
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Install FFmpeg (Required for Video Recording)
```bash
playwright install ffmpeg
```
*(Optional: If you do not have Chrome or Edge installed, run `playwright install chromium`)*

### 5. Build Dashboard Frontend (Pre-built in release packages)
```bash
cd dashboard
npm install
npm run build
cd ..
```

### 6. Run the Application

#### Option A: Windows One-Click (Easiest)
Simply double-click `run.bat` in the root folder.

#### Option B: Terminal Command
```bash
python main.py
```

The Web Dashboard will launch at: **`http://localhost:8000`**

---

## 🤖 Connecting to AI Agents (MCP)

To enable AI agents to autonomously control the browser, add OpenAgent Browser Suite to your agent's MCP configuration file.

### Configuration for Claude Desktop (`claude_desktop_config.json`)
* **Windows Path:** `%APPDATA%\Claude\claude_desktop_config.json`
* **macOS Path:** `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "openagent-browser": {
      "command": "python",
      "args": ["-m", "mcp_server.server"],
      "cwd": "C:/path/to/openagent-browser"
    }
  }
}
```

### Configuration for Cursor IDE (`.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "openagent-browser": {
      "command": "python",
      "args": ["-m", "mcp_server.server"],
      "cwd": "C:/path/to/openagent-browser"
    }
  }
}
```

### Available MCP Tools Reference

| Tool Name | Parameters | Description | Output |
| :--- | :--- | :--- | :--- |
| `browser_start` | `country: str = "US"`<br>`record_video: bool = True`<br>`headless: bool = True` | Initializes Chromium with optional SOCKS5 proxy routing and HD video recording. | Confirmation message with active proxy & video state. |
| `browser_navigate` | `url: str` | Navigates to target URL with anti-bot headers and captures an instant visual snapshot. | HTTP Status, Page Title, Load Time, and **Local Snapshot Path**. |
| `browser_extract` | `selector: str = "body"`<br>`mode: str = "text"` (`"text"` or `"html"`) | Extracts structured clean text, markdown, or HTML from the page. | Extracted text content (up to 5,000 characters). |
| `browser_act` | `action: str` (`"click"`, `"type"`, `"press"`, `"scroll"`)<br>`selector: str`<br>`text: Optional[str]` | Simulates natural human interactions (65ms typing delay, 25-step smooth scrolling). | Action confirmation and **Action Snapshot Path**. |
| `browser_screenshot`| `name: str = "screenshot"` | Captures an on-demand high-resolution PNG screenshot. | Absolute path to saved `.png` file. |
| `browser_close` | *None* | Gracefully closes context, flushes video buffers, and finalizes media recording. | Session duration and **Local Video Artifact Path**. |

---

## 🎙️ Voice Cloning Integration

If you want your agent to narrate its browser actions using your own cloned voice, OABS integrates seamlessly with top open-source zero-shot voice cloning models:

### 1. F5-TTS (Best for Ultra-Realistic Emotion & Tone)
* **Sample Audio Required:** Only 5 to 10 seconds of clear speech (`.wav`).
* **Repository:** [https://github.com/SWivid/F5-TTS](https://github.com/SWivid/F5-TTS)
* **Install:**
  ```bash
  pip install git+https://github.com/SWivid/F5-TTS.git
  ```
* **Launch Web UI:**
  ```bash
  f5-tts_infer-gradio
  ```

### 2. Coqui XTTS-v2 (Best for Direct Python Scripts)
* **Sample Audio Required:** 3 to 6 seconds of clear speech.
* **Repository:** [https://github.com/coqui-ai/TTS](https://github.com/coqui-ai/TTS)
* **Install:**
  ```bash
  pip install TTS
  ```
* **Python Usage Example:**
  ```python
  from TTS.api import TTS
  
  tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
  tts.tts_to_file(
      text="The agent has navigated to the target page and extracted the required table.",
      speaker_wav="my_voice.wav",
      language="en",
      file_path="storage/recordings/agent_narration.wav"
  )
  ```

---

## 📂 Project Directory Layout

```
openagent-browser/
├── api/
│   └── app.py                  # FastAPI REST endpoints & React static server
├── core/
│   ├── browser_engine.py       # Playwright Chromium engine with stealth & visual snapshots
│   ├── proxy_manager.py        # Free SOCKS5 auto-hunter & binary socket handshake validator
│   └── video_recorder.py       # Media store & session video indexer
├── dashboard/                  # React 18 + TypeScript + Tailwind CSS Frontend
│   ├── src/
│   │   ├── components/         # Navbar, CommandCenter, VideoGallery, ProxyManager
│   │   ├── types/              # TypeScript interfaces
│   │   └── App.tsx             # Main dashboard UI
│   ├── dist/                   # Compiled production assets
│   └── package.json
├── mcp_server/
│   └── server.py               # FastMCP stdio server for AI agents
├── storage/
│   └── recordings/             # 60fps WebM video files
│       └── snapshots/          # Real-time visual action snapshots (.png)
├── tests/
│   └── test_best_methods.py    # Automated comprehensive verification test suite
├── main.py                     # Unified entrypoint (FastAPI / MCP)
├── run.bat                     # Windows one-click launcher
├── requirements.txt            # Python dependencies
└── README.md                   # Complete GitHub documentation
```

---

## 🧪 Verification & Testing

To verify all components (SOCKS5 proxy hunting, real-time snapshots, 60fps video generation, and MCP tools) on your system, run the automated test suite:

```bash
python tests/test_best_methods.py
```

Expected output:
```text
============================================================
🚀 STARTING OPENAGENT SYSTEM VERIFICATION TEST
============================================================
[TEST 1] Testing Free SOCKS5 Auto-Hunter...
  ✔ Fetched 7,000+ raw public SOCKS5 proxy candidates in 2.0s
  ✔ Verified live SOCKS5 nodes responding to binary handshakes
[TEST 2] Testing Browser Engine with Snapshots & HD Video Recording...
  ✔ Browser started: ready
  ✔ Navigation complete: HTTP 200, Title: 'Example Domain'
  ✔ Snapshot generated on disk
  ✔ Scroll action performed
  ✔ Video file generated: page@ba899424fae8bc9e1c03bff0a3bafb5e.webm
[TEST 3] Snapshots verification: Total snapshots verified on disk
[TEST 4] Testing MCP Server Tool Contracts...
  ✔ MCP browser_start / browser_navigate / browser_close passed
============================================================
🎉 ALL VERIFICATION TESTS PASSED SUCCESSFULLY! 100% OPERATIONAL
============================================================
```

---

## ❓ Troubleshooting & FAQs

#### Q1: "Playwright cannot find Chromium binary"
**Fix:** OABS automatically detects your system's Google Chrome and Microsoft Edge. If neither is installed, run:
```bash
playwright install chromium
```

#### Q2: "Video files are not being generated"
**Fix:** Ensure FFmpeg is installed via Playwright:
```bash
playwright install ffmpeg
```

#### Q3: "Can I use direct connection instead of proxies?"
**Fix:** Yes! Simply pass `country="direct"` when starting the browser session in the Dashboard, Python code, or via the `browser_start` MCP tool.

#### Q4: "Where are the visual snapshots stored?"
**Fix:** All step snapshots are saved in `storage/recordings/snapshots/` as `.png` files. You can access the most recent snapshot via the API endpoint: `GET http://localhost:8000/api/snapshot/latest`.

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository.
2. Create your feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📄 License

This project is licensed under the **MIT License** — you are free to use, modify, and distribute it for personal, commercial, and research purposes.
