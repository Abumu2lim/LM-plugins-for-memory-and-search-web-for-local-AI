import requests
from datetime import datetime
from bs4 import BeautifulSoup
from ddgs import DDGS
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("search")

@mcp.tool()
def get_current_time() -> str:
    """Get today's date and time. Call this BEFORE any web search about latest or recent things."""
    return datetime.now().astimezone().strftime("%Y-%m-%d %H:%M, %A, UTC%z")

@mcp.tool()
def web_search(query: str) -> list[dict]:
    """Search the web. Returns titles, links and short snippets."""
    return DDGS().text(query, max_results=5)

@mcp.tool()
def fetch_page(url: str) -> str:
    """Open a web page by URL and return its text."""
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()
    return soup.get_text(" ", strip=True)[:6000]

if __name__ == "__main__":
    mcp.run()
