from fastmcp import FastMCP
import requests

# Initialize FastMCP server
mcp = FastMCP("Context7 Clone")


@mcp.tool()
def scrape_web_page(url: str) -> str:
    """
    Scrapes the content of a given URL and returns it in Markdown format using the Jina Reader service.

    Args:
        url: The URL of the web page to scrape.
    """
    jina_url = f"https://r.jina.ai/{url}"
    try:
        response = requests.get(jina_url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        return f"Error scraping the page: {str(e)}"


if __name__ == "__main__":
    mcp.run()
