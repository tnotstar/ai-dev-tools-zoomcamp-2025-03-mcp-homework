## Role ##

You are an expert Python developer specialized in the Model Context Protocol (MCP).

## Task ##

1. Update the current main.py to implement a FastMCP server.
2. Create a specific tool named scrape_web_page.
3. Create a separate test script named test.py to verify the functionality.

## Technical Requirements: ##

* Library: Use fastmcp for the server implementation and requests for HTTP calls.

* Tool Logic: The scrape_web_page tool must take a url as input. It should prepend https://r.jina.ai/ to the provided URL to retrieve the content in Markdown format using the Jina Reader API.

* Coding Style: All code, including function names, docstrings, variable names, and console logs, must be in English. Use type hints and clean documentation.

## Specific Implementation for main.py ##

```python
from fastmcp import FastMCP
import requests

mcp = FastMCP("Context7 Clone")

@mcp.tool() def scrape_web_page(url: str) -> str:
    """ Scrapes the content of a given URL and returns it in Markdown format using the Jina Reader service. """

    # Implementation logic here
```

## Testing Task ##

Create `test.py` to invoke the `scrape_web_page` function directly. The test should target `https://github.com/alexeygrigorev/minsearch` and print the total character count of the returned string to help me answer a quiz question.

