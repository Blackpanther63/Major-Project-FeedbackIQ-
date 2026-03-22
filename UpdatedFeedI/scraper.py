import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "en-US,en;q=0.9"
}


def get_product_link(search_url):
    res = requests.get(search_url, headers=HEADERS)
    soup = BeautifulSoup(res.text, "html.parser")

    link = soup.select_one("a.a-link-normal.s-no-outline")

    if link:
        return "https://www.amazon.in" + link.get("href")

    return None


def get_reviews(url):
    if not url:
        return []

    res = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(res.text, "html.parser")

    reviews = soup.select("span[data-hook='review-body']")

    return [r.text.strip() for r in reviews]