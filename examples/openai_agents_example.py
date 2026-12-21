# pip install openai-agents
import asyncio
from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

async def main():
    async with MCPServerStreamableHttp(params={"url": "https://gethirepulse.xyz/mcp/polymarket"}, name="polymarket-check") as pm:
        agent = Agent(
            name="Trader assistant",
            instructions="Before any Polymarket order, call trade_check and show status, total cost and high risks. "
                         "Re-check if checked_at is older than 10 seconds. Never give investment advice.",
            mcp_servers=[pm],
        )
        result = await Runner.run(agent, "Check a $50 buy of No on will-satoshi-move-any-bitcoin-in-2026.")
        print(result.final_output)

asyncio.run(main())
