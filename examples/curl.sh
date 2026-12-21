#!/bin/sh
# Plain HTTP, no key needed
curl -s "https://gethirepulse.xyz/v1/polymarket/find-market?query=bitcoin&limit=3"
curl -s "https://gethirepulse.xyz/v1/polymarket/trade-check?market=will-satoshi-move-any-bitcoin-in-2026&outcome=No&side=buy&amount_usd=50&limit_price=0.99"
