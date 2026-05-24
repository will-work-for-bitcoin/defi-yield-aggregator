# DeFi Yield Aggregator

Compare yields across DeFi protocols in real-time. Fetches data from DefiLlama API.

## Features
- Real-time APY comparison
- Multi-chain support
- TVL tracking
- Risk assessment (Low/Medium/High)
- Top yield ranking
- Clean, formatted output

## Usage
```bash
python3 yields.py        # Show top 20 yields
python3 yields.py 50     # Show top 50 yields
```

## Example Output
```
======================================================================
DEFI YIELD AGGREGATOR
Updated: 2026-05-24 13:12:34
======================================================================

Top 10 Yields by APY:

Protocol        Pool                 Chain             APY          TVL
--------------------------------------------------------------------------------
apyx-protocol   APXUSD               Ethereum       11.74%      $218.7M
usd-ai          SUSDAI               Arbitrum        7.06%      $299.6M
hastrat         PRIME                Solana          6.66%      $307.5M
drift-staked-s  DSOL                 Solana          6.47%      $238.1M
re              REUSD                Ethereum        6.10%      $190.3M
jupiter-staked  JUPSOL               Solana          6.05%      $442.0M
jito-liquid-st  JITOSOL              Solana          5.68%      $839.9M
benqi-staked-a  SAVAX                Avalanche       5.43%      $246.6M
morpho-blue     SENPYUSDMAIN         Ethereum        5.36%      $271.9M
binance-staked  BNSOL                Solana          5.18%      $944.5M

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
```

## Risk Levels
- **🟢 LOW RISK**: TVL > $100M, APY < 10%, Major chains (Ethereum, Arbitrum, Optimism)
- **🟡 MEDIUM RISK**: TVL $10M-$100M, APY 10-20%, or other established chains
- **🔴 HIGH RISK**: TVL < $10M, APY > 20%, or newer/experimental chains

## API
Uses DefiLlama's free public API (no API key required)

## Support
If this tool helps you, feel free to donate:
**BTC:** `1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9`

## License
MIT
