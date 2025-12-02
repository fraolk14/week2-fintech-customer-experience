from google_play_scraper import Sort, reviews
import pandas as pd

class AppReviewScraper:
    def __init__(self, app_id, bank_name):
        self.app_id = app_id
        self.bank = bank_name

    def scrape(self, count=500):
        result, _ = reviews(
            self.app_id,
            lang='en',
            country='us',
            sort=Sort.NEWEST,
            count=count
        )
        df = pd.DataFrame(result)
        df["bank"] = self.bank
        df["source"] = "Google Play"
        return df[["content", "score", "at", "bank", "source"]]
