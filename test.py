from main import scrape_web_page


def test_scrape():
    url = "https://github.com/alexeygrigorev/minsearch"
    print(f"Scraping {url}...")

    # Since fastmcp.tool replaces the function with a FunctionTool,
    # we use the .fn attribute to invoke the original function directly.
    if hasattr(scrape_web_page, "fn"):
        content = scrape_web_page.fn(url)
    else:
        content = scrape_web_page(url)

    print(content)
    print(f"Total character count: {len(content)}")


if __name__ == "__main__":
    test_scrape()
