import requests
from bs4 import BeautifulSoup
from utils import parse_date, is_within_range

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def scrape_capterra(company_id, start_date, end_date):
    """
    Scrape reviews from Capterra for a given company ID
    """
    all_reviews = []
    page = 1

    while True:
        url = f"https://www.capterra.com/p/{company_id}/reviews/?page={page}"
        print(f"Scraping page {page}")

        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        review_blocks = soup.find_all("div", class_="review")

        if not review_blocks:
            break

        for block in review_blocks:
            try:
                title = block.find("h3").get_text(strip=True)
                body = block.find("p").get_text(strip=True)
                date_text = block.find("time").get("datetime")

                review_date = parse_date(date_text)

                if review_date and is_within_range(review_date, start_date, end_date):
                    all_reviews.append({
                        "title": title,
                        "review": body,
                        "date": str(review_date)
                    })
            except Exception:
                continue

        page += 1

    return all_reviews
