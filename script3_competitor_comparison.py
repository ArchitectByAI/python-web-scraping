# Cell 2 - Competitor Price Comparison

import requests
from bs4 import BeautifulSoup
import pandas as pd

# ── Step 1: Define 3 competitor URLs (all from books.toscrape demo) ──
COMPETITORS = {
    "Store_A": "https://books.toscrape.com/catalogue/page-1.html",
    "Store_B": "https://books.toscrape.com/catalogue/page-2.html",
    "Store_C": "https://books.toscrape.com/catalogue/page-3.html",
}

# ── Step 2: Scrape each store ─────────────────────────────
def scrape_store(url):
    response = requests.get(url)
    response.encoding = "utf-8"
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    products = {}
    for item in soup.select("article.product_pod"):
        name  = item.select_one("h3 a")["title"]
        price = item.select_one(".price_color").text.strip().replace("£", "").replace("Â", "")
        products[name] = float(price)
    return products

# ── Step 3: Collect data from all 3 stores ───────────────
all_data = {}
for store, url in COMPETITORS.items():
    print(f"Scraping {store}...")
    all_data[store] = scrape_store(url)

# ── Step 4: Combine into one DataFrame ───────────────────
df = pd.DataFrame(all_data)
df.index.name = "Book Title"
df.reset_index(inplace=True)

# ── Step 5: Flag missing products (NaN = not sold there) ─
df["Missing At"] = df.apply(
    lambda row: ", ".join(
        store for store in COMPETITORS
        if pd.isna(row[store])
    ), axis=1
)

# ── Step 6: Calculate price gap % between min and max ────
price_cols = list(COMPETITORS.keys())
df["Min Price"] = df[price_cols].min(axis=1)
df["Max Price"] = df[price_cols].max(axis=1)
df["Price Gap %"] = ((df["Max Price"] - df["Min Price"]) / df["Min Price"] * 100).round(2)

# ── Step 7: Flag products where gap exceeds 20% ──────────
df["⚠️ Big Gap"] = df["Price Gap %"].apply(lambda x: "YES" if x > 20 else "")

# ── Step 8: Print summary table ──────────────────────────
print("\n── Full Comparison Table ──")
print(df.to_string(index=False))

print("\n── Products with >20% Price Gap ──")
flagged = df[df["⚠️ Big Gap"] == "YES"][["Book Title", "Store_A", "Store_B", "Store_C", "Price Gap %"]]
print(flagged.to_string(index=False) if not flagged.empty else "None found.")

print("\n── Missing Products ──")
missing = df[df["Missing At"] != ""][["Book Title", "Missing At"]]
print(missing.to_string(index=False) if not missing.empty else "All products available at all stores.")

# ── Step 9: Export to CSV ─────────────────────────────────
df.to_csv("competitor_comparison.csv", index=False)
print("\n✅ Saved to competitor_comparison.csv")
