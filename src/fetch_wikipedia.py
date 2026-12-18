import requests

HEADERS = {"User-Agent": "learning-project (your-email@example.com)"}
BASE = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
        "en.wikipedia/all-access/user/{title}/daily/{start}/{end}")

def fetch_daily_views(title, start, end):
    """Fetch daily Wikipedia page views for a title over a date range."""
    url = BASE.format(title=title, start=start, end=end)
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    return response.json()["items"]

if __name__ == "__main__":
    items = fetch_daily_views("Cryptography", "20261101", "20261130")
    print(len(items), items[0])