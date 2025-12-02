from src.scraper import AppReviewScraper
from src.preprocess import Preprocessor

class ReviewPipeline:
    def __init__(self, app_id, bank_name, outfile):
        self.scraper = AppReviewScraper(app_id, bank_name)
        self.cleaner = Preprocessor()
        self.outfile = outfile

    def run(self):
        df = self.scraper.scrape(500)
        df = self.cleaner.clean(df)
        df.to_csv(self.outfile, index=False)
        return df
