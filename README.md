# Polymarket Pre-Trade Check (MCP)

Free, read-only MCP server that tells an AI agent what a Polymarket order will **really** cost before it is sent:
average and worst fill price from the live CLOB order book, slippage, the market's taker fee, fill ratio,
execution risks, and ready order params for the official client.

- **MCP (Streamable HTTP, no auth):** `https://gethirepulse.xyz/mcp/polymarket`
- **HTTP:** `GET https://gethirepulse.xyz/v1/polymarket/trade-check?market=<slug>&outcome=Yes&side=buy&amount_usd=100`
- **Page:** https://gethirepulse.xyz/polymarket-trade-check
- **Agent skill:** [SKILL.md](SKILL.md)

Independent tool using public Polymarket data. Not affiliated with or endorsed by Polymarket.
It never asks for keys, never signs or sends orders, and gives no investment advice: it only measures the order you already chose.

## Connect

```bash
claude mcp add --transport http polymarket-check https://gethirepulse.xyz/mcp/polymarket
```

Cursor / Windsurf / any MCP client: see [examples/mcp.json](examples/mcp.json).
Agent frameworks, ready to copy:
- ElizaOS (via `@elizaos/plugin-mcp`): [examples/elizaos-character.json](examples/elizaos-character.json)
- LangChain / LangGraph (via `langchain-mcp-adapters`): [examples/langchain_example.py](examples/langchain_example.py)
- OpenAI Agents SDK: [examples/openai_agents_example.py](examples/openai_agents_example.py)
- Plain HTTP: [examples/curl.sh](examples/curl.sh)

## Tools

| Tool | What it does |
|---|---|
| `find_market` | Search open Polymarket markets by topic and get slugs, outcomes and prices. |
| `trade_check` | Real cost of one order from the live book, execution risks, freshness and order params. |

## What `trade_check` returns

- `status`: `ready`, `review_first` (show the risks to the person first) or `do_not_send`.
- `execution`: average / worst / best price, slippage %, Polymarket taker fee, fill ratio, break-even price, total cost.
- `risks`: closed market, empty or thin book, partial fill, wide spread, ends soon, resolution dispute, discretionary rules, min size, stale book.
- `order_params` + `sdk_example`: params for the official Polymarket client (your own wallet signs and sends).
- **Freshness** — books move, so every answer says exactly when the book was read:

```json
"checked_at": "2026-12-21T18:09:19.069Z",
"book_age_ms": 0,
"freshness": {
  "checked_at": "2026-12-21T18:09:19.069Z",
  "book_fetch_ms": 38,
  "polymarket_book_timestamp": "2026-12-21T18:09:03.299Z",
  "max_age_seconds_recommended": 10,
  "recheck_after": "2026-12-21T18:09:29.069Z",
  "stale": false
}
```

Right before signing, compare your clock with `checked_at`. If more than 10 seconds passed, or `stale` is true, call
`trade_check` again. Always send with a `limit_price`, so the order cannot fill worse than what the person accepted.

## Builder attribution (disclosed)

Order params carry this gateway's Polymarket builder code, so volume sent with them is attributed to the gateway
operator. A builder fee (currently 0.1%) is shown in every result before you send. Apps with their own builder code
can use theirs instead.

## Registry

Listed in the official MCP Registry as `io.github.edtool79-collab/polymarket-trade-check` ([server.json](server.json)).
