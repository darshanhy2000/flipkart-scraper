📦 Flipkart Product Scraper

This project is a web scraping tool built using Python + Selenium to extract product details and offers from Flipkart.
It supports multiple product links and stores the results in structured CSV files.

🚀 Features

Scrapes product details (title, price, brand, model, ASIN, etc.)

Extracts offers including bank offers, discounts, and EMI options

Handles multiple product links from an input CSV (fk_link.csv)

Saves results in an output CSV (flipkart_offers_multi.csv) with timestamp

Supports handling hidden offers (expands View More Offers button)

📂 Project Structure
├── NEp_screpping.py          # Main scraping script
├── fk_link.csv               # Input file containing Flipkart product links
├── flipkart_offers_multi.csv # Output file with scraped offers
├── flipkart_cookies.pkl      # (Optional) Stored cookies for session
└── .gitignore                # Ignore cache & cookies

⚙️ Installation

Clone this repo:

git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>


Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


Install dependencies:

pip install -r requirements.txt

▶️ Usage

Add your Flipkart product links in fk_link.csv.
Example:

Brand,Model,Asin,FK link
OnePlus,13,MOBH8CHRK3WUWSDX,https://www.flipkart.com/...


Run the scraper:

python NEp_screpping.py


Scraped data will be saved in flipkart_offers_multi.csv.

📊 Output Sample
Brand	Model	ASIN	Product Title	Price	Offer Type	Offer Description	Timestamp
OnePlus	13	MOBH8CHRK3WU	OnePlus 13...	₹65,999	Bank Offer	10% off on HDFC	2025-09-08 14:32
🛠️ Tech Stack

Python 3.x

Selenium (WebDriver for scraping)

Pandas (Data handling)

📌 TODO (Future Improvements)

Add proxy support for large-scale scraping

Export results to Excel / JSON

Dockerize the scraper for easy deployment
