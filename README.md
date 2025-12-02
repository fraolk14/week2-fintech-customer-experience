10 Academy – Artificial Intelligence Mastery Program
Analyzing Google Play Store Reviews for Three Ethiopian Banks

Author: Fraol Kuma
Date: 26 Nov – 02 Dec 2025

🌍 Project Overview

This Week 2 challenge focuses on analyzing Google Play Store reviews from Ethiopia’s major banking apps:

Commercial Bank of Ethiopia (CBE)

Bank of Abyssinia (BOA)

Dashen Bank

As a Data Analyst at Omega Consultancy, my task is to:

Scrape user reviews from the Google Play Store

Clean and preprocess the data

Analyze sentiment and extract customer experience themes

Store the processed dataset in PostgreSQL

Visualize insights and recommend improvements

This repository contains all code, notebooks, documentation, and scripts used throughout the challenge.

🎯 Business Objective

The goal is to help financial institutions improve:

Customer satisfaction

App reliability

User retention

Feature performance

Support efficiency

This is done by:

Identifying pain points such as login errors, app crashes, slow transfers

Extracting user-requested features

Understanding sentiment trends

Comparing banks across themes & ratings

The final recommendations guide product, marketing, and engineering teams.

🧱 Repository Structure
week2-fintech-customer-experience/
│
├── .vscode/
│   └── settings.json
│
├── .github/
│   └── workflows/
│       └── ci.yml                  # GitHub Actions CI
│
├── data/
│   ├── raw/                        # Raw scraped JSON/CSV
│   └── clean/                      # Cleaned output
│
├── notebooks/
│   ├── eda.ipynb                   # Early EDA & visual exploration
│   └── analysis.ipynb              # Optional deeper analysis
│
├── src/
│   ├── __init__.py
│   ├── scraper.py                  # Google Play scraping logic
│   ├── preprocess.py               # Cleaning and normalization logic
│   └── pipeline.py                 # End-to-end scraping pipeline
│
├── scripts/
│   ├── __init__.py
│   └── run_scraper.py              # CLI script to run scraping
│
├── tests/
│   └── test_scraper.py             # Initial unit tests
│
├── .gitignore
├── requirements.txt
└── README.md

⚙️ Setup Instructions (VS Code)
1️⃣ Clone the repository
git clone https://github.com/fraolk14/week2-fintech-customer-experience.git
cd week2-fintech-customer-experience
code .

2️⃣ Create a virtual environment
python -m venv .venv


Activate:

Windows

.venv\Scripts\activate


Mac/Linux

source .venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

🗂 Task 1 – Data Collection & Preprocessing

This task includes Git setup, web scraping, cleaning, CI/CD, and documentation.

🔍 1. Web Scraping (google-play-scraper)

Reviews are scraped using:

from google_play_scraper import reviews


Each app is scraped for ≥ 400 reviews, meeting the KPI of 1,200 total reviews.

Fields collected:

review text

star rating

date

bank name

source

Scripts used:

src/scraper.py

scripts/run_scraper.py

🧽 2. Preprocessing

Cleaning steps include:

renaming columns

removing duplicates

handling missing values

normalizing dates (YYYY-MM-DD)

saving cleaned CSV files

Example output files:

data/clean/cbe_clean.csv
data/clean/boa_clean.csv
data/clean/dashen_clean.csv

🧪 3. Continuous Integration (GitHub Actions)

CI runs automatically on each push or pull request:

Installs dependencies

Runs basic tests

Ensures repository integrity

Workflow file: .github/workflows/ci.yml

🔧 4. How to Run the Pipeline
Example execution:
python scripts/run_scraper.py


This produces cleaned CSVs inside data/clean/.

🧠 Task Requirements Breakdown (For Reviewers)
Task 1 deliverables completed:

✔ GitHub repo created
✔ task-1 branch created & used
✔ Proper commit frequency
✔ Web scraping implemented
✔ Preprocessing implemented
✔ Folder structure implemented
✔ CI pipeline implemented
✔ README.md written (this file)
✔ Data stored in data/raw and data/clean

📈 Upcoming Tasks (2–4 Overview)
🔹 Task 2: Sentiment & Thematic Analysis

Sentiment model: DistilBERT or TextBlob/VADER

Extracting keywords and themes

Clustering into 3–5 customer experience themes

🔹 Task 3: PostgreSQL Database Storage

Create database: bank_reviews

Create banks & reviews tables

Insert processed data using psycopg2

Validate with SQL queries

🔹 Task 4: Insights & Visualizations

Sentiment distributions

Heatmaps

Keyword clouds

Theme comparisons

Recommendations for each bank

💼 Professional Practices Followed
✔ Version Control

Feature branches: task-1, task-2, task-3

Meaningful commit messages

Pull Requests with CI checks

✔ Documentation

Inline comments

Modular, readable code

This README describes methods clearly

✔ Collaboration & Communication

Code structured for teamwork

Reports organized for stakeholders

✔ Time Management

Tasks broken into daily achievable parts

Regular commits to track progress

🏆 Summary

This repository provides a complete implementation of Task 1 for Week 2:

Robust data scraping pipeline

Proper data-cleaning workflow

Modular and testable code

GitHub Actions CI

Clean and professional code organization

Foundation for sentiment analysis, NLP theming, and database engineering

📬 Contact

For any questions related to the project:

Fraol Kuma
Email: fraolkuma1429@gmail.com
Slack: @Fraol (within 10 Academy workspace)