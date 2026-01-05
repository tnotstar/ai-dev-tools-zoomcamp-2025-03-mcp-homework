Task: Create a professional README.md file for this project in English.

The documentation must include the following sections:

    Project Title: Context7 Clone - MCP Server.

    Description: A brief overview explaining that this is a Model Context Protocol (MCP) server built with Python and FastMCP. Mention its capabilities: web scraping via Jina Reader and local documentation search using minsearch.

    Features:

        scrape_web_page tool: Converts any URL to Markdown.

        Local Search: Indexes FastMCP documentation for quick retrieval.

    Prerequisites: Mention uv as the package manager and Python 3.10+.

    Installation & Setup: > * uv sync

        How to run the server: uv run main.py

    Usage: Examples of how to invoke the tools and how the indexing process works.

    Technical Stack: FastMCP, Requests, Minsearch, and Jina Reader API.

Tone: Professional, technical, and concise. Ensure all paths and filenames mentioned match the project structure we have built (main.py, search.py, test.py).