from fastmcp import FastMCP

mcp = FastMCP("ticket-tools")

@mcp.tool
def search_docs(query: str) -> str:
    """
    Search the product docs for passages that answer a how-to question.
    """
    return "Placeholder: No results found for query: " + query

if __name__ == "__main__":
    mcp.run()