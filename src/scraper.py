import requests
from bs4 import BeautifulSoup
import pandas as pd

HEADERS = {"User-Agent":"Mozilla/5.0 (compatible; job-scraper/1.0)"}

def scrape_example_indeed(query="data+scientist", location="Netherlands", limit=10):
    # This is only a template and may require adjustment for real sites
    base = "https://www.indeed.com/jobs"
    params = {"q": query, "l": location}
    r = requests.get(base, params=params, headers=HEADERS, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")
    cards = soup.select(".result")[:limit]
    rows = []
    for c in cards:
        title = c.select_one("h2")
        title = title.get_text(strip=True) if title else ""
        company = c.select_one(".company")
        company = company.get_text(strip=True) if company else ""
        location = c.select_one(".location")
        location = location.get_text(strip=True) if location else ""
        desc = c.select_one(".summary")
        desc = desc.get_text(strip=True) if desc else ""
        rows.append({"title":title, "company":company, "location":location, "description":desc})
    return pd.DataFrame(rows)