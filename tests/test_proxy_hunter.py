import asyncio
from core.proxy_manager import auto_proxy_pool

async def main():
    print("▶ 1. Fetching raw free proxy lists from public GitHub & Proxyscrape repos...")
    count = await auto_proxy_pool.fetch_fresh_candidates()
    print(f"   [OK] Downloaded {count} raw proxy candidates!")

    print("\n▶ 2. Scanning & testing proxies concurrently to find live ('zinda') ones...")
    live_count = await auto_proxy_pool.refresh_pool(target_count=10)
    print(f"   [OK] Found {live_count} 100% verified LIVE proxies!")

    for i, p in enumerate(auto_proxy_pool.live_pool[:5], 1):
        print(f"   Node #{i}: {p.server} | Latency: {p.latency_ms}ms | Country: {p.country_code}")

    print("\n▶ 3. Testing Playwright proxy config delivery...")
    config = auto_proxy_pool.get_live_proxy_config()
    print("   Ready for browser:", config)

if __name__ == "__main__":
    asyncio.run(main())
