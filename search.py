import zipfile
import minsearch


def implement_search():
    # Step 1: Data Acquisition (already handled by downloads)
    zip_path = "fastmcp-main.zip"

    documents = []

    # Step 2: Data Processing
    with zipfile.ZipFile(zip_path, "r") as z:
        for info in z.infolist():
            # Check for .md and .mdx files and ignore directories
            if not info.is_dir() and (
                info.filename.endswith(".md") or info.filename.endswith(".mdx")
            ):
                # Path Cleaning: Strip the root directory name
                # E.g., fastmcp-main/docs/file.md -> docs/file.md
                parts = info.filename.split("/", 1)
                if len(parts) > 1:
                    cleaned_path = parts[1]
                else:
                    cleaned_path = info.filename

                with z.open(info.filename) as f:
                    content = f.read().decode("utf-8")

                documents.append({"content": content, "filename": cleaned_path})

    # Step 3: Indexing
    index = minsearch.Index(text_fields=["content"], keyword_fields=["filename"])

    index.fit(documents)

    # Step 4: Implementation & Verification
    # Perform a search for the query "demo" and returns the top 5 results.
    query = "demo"
    results = index.search(query=query, num_results=5)

    if results:
        # Print the filename of the first result returned by the search.
        print(results[0]["filename"])
    else:
        print("No results found.")


if __name__ == "__main__":
    implement_search()
