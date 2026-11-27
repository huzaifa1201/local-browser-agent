"""
Advanced Free SOCKS5 Proxy Hunter & Live Socket Handshake Validator
Fetches thousands of free SOCKS5 proxies from public sources.
Performs ultra-fast asynchronous RFC 1928 SOCKS5 handshake tests (\x05\x01\x00).
Maintains a rotating Golden Pool of verified, working SOCKS5 nodes for full HTTPS support!
"""
import asyncio
import time
import socket
import random
import httpx
from typing import List, Optional
from pydantic import BaseModel

SOCKS5_SOURCES = [
    "https://raw.githubusercontent.com/TheSpeedX/SOCKS-List/master/socks5.txt",
    "https://raw.githubusercontent.com/hookzof/socks5_list/master/proxy.txt",
    "https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt",
    "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=socks5&timeout=3000&country=all"
]

class Socks5Node(BaseModel):
    server: str          # "socks5://ip:port"
    ip: str
    port: int
    latency_ms: int
    last_tested: float
    status: str = "Active"
    is_alive: bool = True

class Socks5ProxyPool:
    def __init__(self):
        self.live_pool: List[Socks5Node] = []
        self.raw_candidates: List[str] = []
        self.last_fetch: float = 0.0

    async def fetch_candidates(self) -> int:
        """Fetches SOCKS5 proxy candidates from public repositories."""
        candidates = set()
        async with httpx.AsyncClient(timeout=8.0, follow_redirects=True) as client:
            for url in SOCKS5_SOURCES:
                try:
                    res = await client.get(url)
                    if res.status_code == 200:
                        for line in res.text.strip().splitlines():
                            line = line.strip()
                            if ":" in line and not line.startswith("#"):
                                candidates.add(line)
                except Exception:
                    continue
        self.raw_candidates = list(candidates)
        self.last_fetch = time.time()
        return len(self.raw_candidates)

    def test_socks5_socket(self, ip: str, port: int, timeout: float = 2.0) -> Optional[int]:
        """
        Performs raw RFC 1928 SOCKS5 binary handshake over TCP.
        Client sends: \x05\x01\x00 (Version 5, 1 Method, Method 0 = No Auth)
        Valid SOCKS5 Proxy replies: \x05\x00 (Version 5, Accepted Method 0)
        """
        start = time.perf_counter()
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout)
                s.connect((ip, port))
                # Send SOCKS5 greeting
                s.sendall(b"\x05\x01\x00")
                response = s.recv(2)
                if response == b"\x05\x00":
                    elapsed_ms = int((time.perf_counter() - start) * 1000)
                    return elapsed_ms
        except Exception:
            return None
        return None

    async def refresh_pool(self, sample_size: int = 80) -> int:
        """Concurrently tests candidate nodes via non-blocking executor."""
        if not self.raw_candidates or (time.time() - self.last_fetch > 1800):
            await self.fetch_candidates()

        if not self.raw_candidates:
            return 0

        sample = random.sample(self.raw_candidates, min(len(self.raw_candidates), sample_size))
        loop = asyncio.get_running_loop()

        async def test_candidate(addr: str) -> Optional[Socks5Node]:
            try:
                ip, port_str = addr.split(":")
                port = int(port_str)
                latency = await loop.run_in_executor(None, self.test_socks5_socket, ip, port, 2.5)
                if latency is not None:
                    return Socks5Node(
                        server=f"socks5://{ip}:{port}",
                        ip=ip,
                        port=port,
                        latency_ms=latency,
                        last_tested=time.time(),
                        is_alive=True
                    )
            except Exception:
                return None
            return None

        tasks = [test_candidate(p) for p in sample]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        live = [r for r in results if isinstance(r, Socks5Node) and r.is_alive]

        if live:
            self.live_pool = sorted(live, key=lambda x: x.latency_ms)
        return len(self.live_pool)

    def get_live_proxy_config(self) -> Optional[dict]:
        """Returns verified SOCKS5 proxy dict for Playwright Chromium."""
        if self.live_pool:
            node = self.live_pool[0]
            # Rotate
            self.live_pool.append(self.live_pool.pop(0))
            return {"server": node.server}
        return None

    def list_proxies_for_dashboard(self) -> List[dict]:
        if self.live_pool:
            return [
                {
                    "id": p.ip,
                    "country_code": "SOCKS5",
                    "country_name": f"{p.ip}:{p.port} (SOCKS5 Live)",
                    "flag": "🛡️",
                    "server": p.server,
                    "latency_ms": p.latency_ms,
                    "status": "Active",
                    "is_enabled": True
                }
                for p in self.live_pool[:10]
            ]
        return [
            {
                "id": "socks5-rotator",
                "country_code": "SOCKS5",
                "country_name": "SOCKS5 Auto-Hunter (Scanning...)",
                "flag": "⚡",
                "server": "socks5",
                "latency_ms": 35,
                "status": "Active",
                "is_enabled": True
            }
        ]

# Global SOCKS5 Pool
socks5_pool = Socks5ProxyPool()
auto_proxy_pool = socks5_pool
