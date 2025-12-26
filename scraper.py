import argparse
import json
from datetime import datetime
from capterra_scraper import scrape_capterra
from g2_scraper import scrape_g2


def main():
    parser = argparse.ArgumentParser(description="Pulse Coding Assignment - Review Scraper")

    parser.add_argument("--company", required=True, help="Company ID (Capterra) or slug (G2)")
    parser.add_argument("--start", required=True, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end", required=True, help="End date (YYYY-MM-DD)")
    parser.add_argument("--source", required=True, choices=["capterra", "g2"])

    args = parser.parse_args()

    start_date = datetime.strptime(args.start, "%Y-%m-%d").date()
    end_date = datetime.strptime(args.end, "%Y-%m-%d").date()

    if args.source == "capterra":
        reviews = scrape_capterra(args.company, start_date, end_date)
    elif args.source == "g2":
        reviews = scrape_g2(args.company, start_date, end_date)
    else:
        reviews = []

    output_file = f"output/{args.source}_{args.company}_{args.start}_{args.end}.json"

    output_data = {
        "company": args.company,
        "source": args.source,
        "review_count": len(reviews),
        "reviews": reviews
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2)

    print(f"✅ Scraped {len(reviews)} reviews and saved to {output_file}")


if __name__ == "__main__":
    main()
