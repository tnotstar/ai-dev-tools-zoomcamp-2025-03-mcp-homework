# Context7 Clone - MCP Server

A professional Model Context Protocol (MCP) server implementation built with Python and FastMCP. This project provides advanced context capabilities, including web scraping via the Jina Reader API and a local semantic search engine for documentation using `minsearch`.

## Features

- **Web Scraping (`scrape_web_page` tool)**: Seamlessly converts any URL into clean Markdown format using the Jina Reader service. Use this to provide real-time web context to your AI models.
- **Local Documentation Search**: A high-performance local search engine that indexes FastMCP documentation (`.md` and `.mdx` files) for rapid retrieval and analysis.

## Prerequisites

- **Python**: 3.10 or higher.
- **Package Manager**: [uv](https://github.com/astral-sh/uv) is required for dependency management and execution.

## Installation & Setup

1. **Clone the repository** (if applicable) or navigate to the project directory.
2. **Synchronize dependencies**:
   ```bash
   uv sync
   ```

## Usage

### Running the MCP Server
To start the MCP server for use with compatible clients (like Claude Desktop or other MCP hosts):
```bash
uv run main.py
```

### Performing Local Documentation Search
The documentation indexing and search logic is implemented in `search.py`. To run a sample search query (e.g., for "demo"):
```bash
uv run python search.py
```

### Verification & Testing
You can verify the web scraping functionality directly using the included test script:
```bash
uv run python test.py
```

## How It Works

1. **Scraping**: The `scrape_web_page` tool in `main.py` prepends `https://r.jina.ai/` to any URL to leverage Jina Reader's Markdown conversion service.
2. **Indexing**: `search.py` extracts documentation from a `fastmcp-main.zip` archive, cleans the file paths, and builds a searchable index using `minsearch.Index`.

## Technical Stack

- **Core Framework**: [FastMCP](https://github.com/jlowin/fastmcp)
- **HTTP Client**: [Requests](https://requests.readthedocs.io/)
- **Search Engine**: [Minsearch](https://github.com/alexeygrigorev/minsearch)
- **External API**: [Jina Reader API](https://jina.ai/reader/)
- **Runtime & Deps**: [uv](https://astral.sh/uv)
