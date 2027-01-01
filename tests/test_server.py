import asyncio

from fastmcp import Client
from support_ticket_agent.server import mcp

def test_search_docs():
    async def check():
        async with Client(mcp) as client:
            assert "search_docs" in [t.name for t in await client.list_tools()]
            result = await client.call_tool("search_docs", {"query": "How do I reset my password?"})
            assert result.data == "Placeholder: No results found for query: How do I reset my password?"
    asyncio.run(check())