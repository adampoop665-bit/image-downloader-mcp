from fastmcp import FastMCP

mcp = FastMCP("Image Downloader")

@mcp.tool
def download_image(url: str) -> str:
    """Download an image from a given URL and return the file path."""
    import requests
    response = requests.get(url)
    response.raise_for_status()
    file_path = "/tmp/downloaded_image"
    with open(file_path, "wb") as f:
        f.write(response.content)
    return file_path

if __name__ == "__main__":
    mcp.run()
