from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd
import time


class OddsPortalScraper:

    def __init__(self, url):
        self.url = url

    def fetch_page(self):
        with sync_playwright() as p:
            browser = p.chromium.launch(
                headless=False,                
            )
            context = browser.new_context(
                user_agent=(
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/122.0.0.0 Safari/537.36"
                     ),
                locale="en-GB",
                timezone_id="Europe/London",
                geolocation={"longitude": -0.1278, "latitude": 51.5074},  # London
                permissions=["geolocation"],
                viewport={"width": 1280, "height": 900},
                )
            page = context.new_page()

            page.goto(self.url, wait_until="networkidle", timeout=100000)
            time.sleep(3)

            html = page.content()

            browser.close()

        return html

    
