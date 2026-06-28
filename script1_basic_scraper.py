import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"
response = requests.get(URL)
response.encoding = "utf-8"          # ← add this line
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")

products = []
for item in soup.select("article.product_pod"):
    name = item.select_one("h3 a")["title"]
    price = item.select_one(".price_color").text.strip().replace("£", "$")

    products.append({"name": name, "price": price})

print(f"{'#':<4} {'Price':<10} {'Book Title'}")
print("-" * 70)
for i, p in enumerate(products, 1):
    print(f"{i:<4} {p['price']:<10} {p['name']}")
