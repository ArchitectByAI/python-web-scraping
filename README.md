# python-web-scraping
“Beginner Python web scraping tutorials”
users should run pip install requests beautifulsoup4 first before running the script.
# Cell 1 - Install libraries
import subprocess
subprocess.run(["pip", "install", "requests", "beautifulsoup4", "pandas"])

Here’s what each part does:

Cell 1 — Installs the two libraries you need (uncomment the !pip line if they’re not already installed in Colab).

Cell 2 — Imports requests (fetches web pages) and BeautifulSoup (parses HTML).

Cell 4 — requests.get() downloads the page. raise_for_status() throws an error immediately if the site is down, so you get a clear message instead of a confusing crash later.

Cell 5 — soup.select("article.product_pod") finds every product card using a CSS selector. For each one, it grabs the full book title (from the title attribute) and the price text.

Cell 6 — Prints a tidy table of results.

Why books.toscrape.com? It’s a site built specifically for scraping practice — no login, no bot-blocking, no ethical concerns.

To adapt this to another site, open the page in your browser, right-click a product → Inspect, and find the HTML tags/classes for the name and price, then update the soup.select() calls accordingly.

#script-2#
# Cell 1 - Install libraries
import subprocess
subprocess.run(["pip", "install", "requests", "beautifulsoup4", "pandas"])
subprocess.run(["pip", "install", "pandas"])

What each step does:

	•	Step 1–2 — Fetches and parses the page, strips the £ symbol so prices become clean numbers
	•	Step 3 — Loads everything into a DataFrame (like a spreadsheet in Python)
	•	Step 4 — mean() calculates the average price across all books
	•	Step 5 — idxmax() and idxmin() find the rows with highest and lowest price
	•	Step 6 — to_csv() saves the full table as a CSV file you can open in Excel or Google Sheets

The CSV file will appear in Carnets’ file browser after you run it!


#script-3#
# Cell 1 - Install any missing libraries
import subprocess
subprocess.run(["pip", "install", "requests", "beautifulsoup4", "pandas"])
What each step does:

	•	Step 2 — scrape_store() is a reusable function that scrapes any URL and returns a dictionary of {name: price}
	•	Step 3 — Loops through all 3 competitors and collects their data
	•	Step 4 — Merges everything into one wide DataFrame so prices sit side by side
	•	Step 5 — Any NaN means that store doesn’t carry that product — flagged in the “Missing At” column
	•	Step 6–7 — Calculates the % gap between cheapest and most expensive store per product, flags anything over 20%
	•	Step 9 — Exports the full comparison to CSV


