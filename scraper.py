from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

url = "https://www.shl.com/solutions/products/product-catalog/"

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get(url)

time.sleep(10)

links = driver.find_elements(By.TAG_NAME, "a")

data = []

for link in links:

    text = link.text.strip()

    href = link.get_attribute("href")

    if text and href:

        if "product-catalog" in href:

            data.append({
                "name": text,
                "url": href
            })

df = pd.DataFrame(data)

df.drop_duplicates(inplace=True)

df.to_csv("catalog.csv", index=False)

print("Catalog saved successfully")

print(df.head())

driver.quit()