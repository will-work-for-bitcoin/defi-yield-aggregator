#!/usr/bin/env python3
"""
DeFi Yield Aggregator - Compare yields across protocols
Fetches APY data from DefiLlama API

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import json
import urllib.request
import sys
from datetime import datetime

def fetch_defillama_yields():
    """Fetch top yields from DefiLlama API"""
    url = "https://yields.llama.fi/pools"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=20) as response:
        data = json.loads(response.read())
    return data.get('data', [])[:100]

def display_yields(pools, limit=20):
    """Display top yields"""
    print("=" * 80)
    print("DEFI YIELD AGGREGATOR")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    sorted_pools = sorted(pools, key=lambda x: float(x.get('apy', 0)), reverse=True)
    
    print(f"\nTop {min(limit, len(sorted_pools))} Yields by APY:\n")
    print(f"{'Protocol':<15} {'Pool':<20} {'Chain':<12} {'APY':>8} {'TVL':>12}")
    print("-" * 80)
    
    for pool in sorted_pools[:limit]:
        if pool.get('apy') and float(pool.get('apy', 0)) > 0:
            protocol = pool.get('project', 'Unknown')[:14]
            pool_name = pool.get('symbol', pool.get('pool', 'Unknown'))[:19]
            chain = pool.get('chain', 'Unknown')[:11]
            apy = float(pool['apy'])
            tvl = float(pool.get('tvlUsd', 0))
            if tvl >= 1e9:
                tvl_str = f"${tvl/1e9:,.2f}B"
            elif tvl >= 1e6:
                tvl_str = f"${tvl/1e6:,.1f}M"
            else:
                tvl_str = f"${tvl:,.0f}"
            print(f"{protocol:<15} {pool_name:<20} {chain:<12} {apy:>7.2f}% {tvl_str:>12}")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    try:
        limit = int(sys.argv[1]) if len(sys.argv) > 1 else 20
        pools = fetch_defillama_yields()
        display_yields(pools, limit)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
