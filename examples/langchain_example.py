# pip install langchain-mcp-adapters langgraph langchain-anthropic
# Loads the two read-only tools (find_market, trade_check) into a LangGraph agent.
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

async def main():
    client = MultiServerMCPClient({
        "polymarket-check": {"url": "https://gethirepulse.xyz/mcp/polymarket", "transport": "streamable_http"}
    })
    tools = await client.get_tools()
    agent = create_react_agent("anthropic:claude-sonnet-5-5", tools)
    out = await agent.ainvoke({"messages": [{
        "role": "user",
        "content": "Before I buy $50 of 'No' on will-satoshi-move-any-bitcoin-in-2026, what will it really cost and what are the risks?",
    }]})
    print(out["messages"][-1].content)

asyncio.run(main())
