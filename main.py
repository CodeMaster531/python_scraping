from scraper.oddsportal_scraper import OddsPortalScraper


def main():
    url = "https://www.betfred.com/sports/football"

    scraper = OddsPortalScraper(url)

    html = scraper.fetch_page()

    output_file = "page.html"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"HTML saved to {output_file}")



if __name__ == "__main__":
    main()
