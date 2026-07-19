# Web Scraper Python

This is a web scraper built in Python to collect book catalog data straight from a site's HTML.

The target is [books.toscrape.com](https://books.toscrape.com), a public site created specifically for web scraping practice — it's not a real commercial site, so there's no terms-of-service concern involved.

## What the script does

1. Accesses the first page of the catalog
2. For each book, extracts:
   - title
   - price
   - rating (1 to 5 stars)
   - stock availability
   - product link
3. Automatically follows pagination to the next page until there are no more pages
4. Saves everything to `output/livros.csv`

## How to run

```bash
pip install -r requirements.txt
python src/scraper.py
```

## Structure

```
web-scraper-python/
├── src/
│   └── scraper.py       # main script
├── output/               # generated automatically when run
├── .gitignore
└── requirements.txt
```

## Tech stack

- **requests** — makes the HTTP requests to download the pages
- **BeautifulSoup** — parses the HTML and locates the data

## Ethical scraping practices applied

- **Delay between requests** (`DELAY_SECONDS`) — avoids overloading the server, even on a site built for this purpose
- **Identified User-Agent** — the request identifies itself, instead of spoofing a browser to hide its origin
- **Network error handling** — if a page fails, the script warns and stops, instead of breaking with no explanation
- **Relative URL resolution based on the current page** — the site uses different relative paths depending on where the page is, and the script handles that correctly

## About using this on another site

This scraper was built for the specific structure of books.toscrape.com. To point it at another site, the HTML is different, so the selectors (`article.product_pod`, `.price_color`, etc.) would need to be adjusted to match that site's structure — and, more importantly, it's essential to check the site's `robots.txt` and terms of service before scraping it.

## Possible improvements

- Also save to Excel/JSON format
- Add a category filter
- Run in parallel (multiple pages at once) for more speed
