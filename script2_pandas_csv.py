# Cell 2 - Full Scraper with Pandas Analysis

import requests
from bs4 import BeautifulSoup
import pandas as pd

# ── Step 1: Fetch the page ────────────────────────────────
URL = "https://books.toscrape.com/"
response = requests.get(URL)
response.encoding = "utf-8"
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")

# ── Step 2: Scrape product names and prices ───────────────
products = []
for item in soup.select("article.product_pod"):
    name  = item.select_one("h3 a")["title"]
    price = item.select_one(".price_color").text.strip().replace("£", "").replace("Â", "")
    products.append({"Book Title": name, "Price ($)": float(price)})

# ── Step 3: Load into a Pandas DataFrame ─────────────────
df = pd.DataFrame(products)
print("── All Products ──")
print(df.to_string(index=False))

# ── Step 4: Calculate average price ──────────────────────
average = df["Price ($)"].mean()
print(f"\n── Average Price: ${average:.2f}")

# ── Step 5: Highest and lowest priced products ───────────
highest = df.loc[df["Price ($)"].idxmax()]
lowest  = df.loc[df["Price ($)"].idxmin()]
print(f"\n── Most Expensive: {highest['Book Title']} (${highest['Price ($)']:.2f})")
print(f"── Cheapest:       {lowest['Book Title']}  (${lowest['Price ($)']:.2f})")

# ── Step 6: Export to CSV ─────────────────────────────────
df.to_csv("books.csv", index=False)
print("\n✅ Results saved to books.csv")
