import requests
from bs4 import BeautifulSoup

url = "https://blog.python.org/blog/"

response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Find all post title links
post_links = soup.select('a[href^="/2026/"]')

for post_link in post_links:
    title = post_link.get_text(strip=True)

    # Find the parent element containing title, author and date
    parent = post_link.parent

    print("Title:", title)

    # Print text from the parent to inspect the structure
    print("Info:", parent.get_text(" ", strip=True))

    print("-" * 80)
