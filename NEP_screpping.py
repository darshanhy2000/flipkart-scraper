import time
import pickle
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os

# ----------------------------
# CONFIGURATION
# ----------------------------
input_file = "fk_link.csv"  # Can be .csv or .xlsx
cookies_file = "flipkart_cookies.pkl"
output_file = "flipkart_offers_multi.csv"

# ----------------------------
# LOAD URLS (support both CSV and Excel)
# ----------------------------
if input_file.endswith(".csv"):
    df_urls = pd.read_csv(input_file)
elif input_file.endswith((".xls", ".xlsx")):
    df_urls = pd.read_excel(input_file, engine="openpyxl")
else:
    raise ValueError("Input file must be .csv or .xlsx")

# ----------------------------
# SETUP DRIVER
# ----------------------------
options = webdriver.ChromeOptions()
options.add_argument("start-maximized")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 15)

# ----------------------------
# MANUAL LOGIN (first time only)
# ----------------------------
# try:
#     # Try loading cookies first
#     driver.get("https://www.flipkart.com")
#     cookies = pickle.load(open(cookies_file, "rb"))
#     for cookie in cookies:
#         if "sameSite" in cookie:
#             del cookie["sameSite"]
#         if "expiry" in cookie:
#             cookie["expiry"] = int(cookie["expiry"])
#         driver.add_cookie(cookie)
#     driver.refresh()
#     print("✅ Cookies loaded successfully.")
# except FileNotFoundError:
#     # If cookies not found, ask user to log in manually
#     driver.get("https://www.flipkart.com")
#     input("⚠️ Please log in manually, then press Enter here...")
#     pickle.dump(driver.get_cookies(), open(cookies_file, "wb"))
#     print("✅ Cookies saved for future use.")
# ----------------------------
# MANUAL LOGIN (first time only / load cookies)
# ----------------------------
driver.get("https://www.flipkart.com")
time.sleep(5)  # wait for page to fully load

cookies_loaded = False
if os.path.exists(cookies_file):
    try:
        cookies = pickle.load(open(cookies_file, "rb"))
        for cookie in cookies:
            if "sameSite" in cookie:
                del cookie["sameSite"]
            if "expiry" in cookie:
                cookie["expiry"] = int(cookie["expiry"])
            driver.add_cookie(cookie)
        driver.refresh()
        time.sleep(5)
        cookies_loaded = True
        print("✅ Cookies loaded successfully.")
    except:
        cookies_loaded = False

if not cookies_loaded:
    input("⚠️ Please log in manually, then press Enter here...")
    pickle.dump(driver.get_cookies(), open(cookies_file, "wb"))
    print("✅ Cookies saved for future use.")



# ----------------------------
# SCRAPE EACH LINK
# ----------------------------
all_offers = []

for idx, row in df_urls.iterrows():
    brand = row['Brand']
    model = row['Model']
    asin = row['Asin']
    url = row['FK link']

    # Load product page
    driver.get(url)
    time.sleep(5)

    # Product title & price
    try:
        title = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.B_NuCI, span.VU-ZEz"))
        ).text
        price = driver.find_element(By.CSS_SELECTOR, "div._30jeq3._16Jk6d, div.Nx9bqj.CxhGGd").text
    except:
        title = "Not Found"
        price = "Not Found"

    # Expand all offers
    while True:
        try:
            btn = driver.find_element(By.XPATH, "//span[contains(text(),'View') and contains(text(),'offers')]")
            driver.execute_script("arguments[0].scrollIntoView(true);", btn)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", btn)
            time.sleep(2)
        except:
            break
    time.sleep(2)

    # Scrape offers
    offer_elements = driver.find_elements(By.CSS_SELECTOR, "li.kF1Ml8.col")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for offer in offer_elements:
        try:
            offer_type = offer.find_element(By.CSS_SELECTOR, "span.ynXjOy").text.strip()
            offer_desc = offer.text.replace(offer_type, "").strip()
        except:
            continue

        all_offers.append({
            "Brand": brand,
            "Model": model,
            "ASIN": asin,
            "FK_link": url,
            "Product_Title": title,
            "Price": price,
            "Offer_Type": offer_type,
            "Offer_Description": offer_desc,
            "Timestamp": timestamp
        })

# ----------------------------
# CLOSE DRIVER
# ----------------------------
driver.quit()

# ----------------------------
# SAVE TO CSV (append mode)
# ----------------------------
df_new = pd.DataFrame(all_offers)

if os.path.exists(output_file):
    df_existing = pd.read_csv(output_file, encoding="utf-8-sig")
    df_combined = pd.concat([df_existing, df_new], ignore_index=True)
    df_combined.to_csv(output_file, index=False, encoding="utf-8-sig")
else:
    df_new.to_csv(output_file, index=False, encoding="utf-8-sig")

print(f"✅ Scraping completed. Total offers scraped: {len(all_offers)}")
print(f"✅ Data saved/appended to {output_file}")
