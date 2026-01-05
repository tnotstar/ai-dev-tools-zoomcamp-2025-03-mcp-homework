Role: Expert Python Developer.

Task: Implement a local search engine for FastMCP documentation using minsearch.

Step 1: Setup & Data Acquisition

    Check if fastmcp-main.zip exists; if not, download it from https://github.com/jlowin/fastmcp/archive/refs/heads/main.zip.

    Download the minsearch.py file from https://github.com/alexeygrigorev/minsearch/raw/main/minsearch.py to use it as a local module if it's not already in the project.

Step 2: Data Processing

    Extract and iterate over all .md and .mdx files within the ZIP.

    Path Cleaning: Strip the root directory name from the paths (e.g., fastmcp-main/docs/file.md becomes docs/file.md).

    Store the data in a list of dictionaries with two fields: content (the text of the file) and filename (the cleaned path).

Step 3: Indexing

    Initialize a minsearch.Index with text_fields=["content"] and keyword_fields=["filename"].

    Fit the index using the processed documents.

Step 4: Implementation & Verification

    Create a script named search.py.

    Implement a function that performs a search for the query "demo" and returns the top 5 results.

    Print the filename of the first result returned by the search.

Language Requirement: All comments and code must be in English.

