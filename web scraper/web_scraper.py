import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://example.com"  # URL of the target site

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print("Erreur:", e)
    exit()

soup = BeautifulSoup(response.text, "html.parser")

links = set()

for tag in soup.find_all("a"):
    href = tag.get("href")
    if href:
        full_url = urljoin(url, href)
        links.add(full_url)

for link in links:
    print(link)

print("\nTotal de liens trouvés:", len(links))
