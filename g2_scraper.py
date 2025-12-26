import requests
from bs4 import BeautifulSoup
from utils import parse_date, is_within_range

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def scrape_g2(company_slug, start_date, end_date):
    """
    Scrape G2 reviews for a given company slug
    """
    all_reviews = []
    page = 1

    while True:
        url = f"https://www.g2.com/products/{company_slug}/reviews?page={page}"
        print(f"Scraping G2 page {page}")

        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        review_blocks = soup.find_all("div", class_="paper")  # G2 review container

        if not review_blocks:
            break

        for block in review_blocks:
            try:
                title_tag = block.find("h3")
                body_tag = block.find("p")
                date_tag = block.find("time")

                if not title_tag or not body_tag or not date_tag:
                    continue

                title = title_tag.get_text(strip=True)
                body = body_tag.get_text(strip=True)
                date_text = date_tag.get("datetime")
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
