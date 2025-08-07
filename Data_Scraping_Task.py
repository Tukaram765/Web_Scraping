import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
import time
import gc

base_url = "https://www.geonames.org/search.html"
headers = {
    "User-Agent": "Mozilla/5.0"
}

all_data = []
start_row = 0

while True:
    params = {
        "q": "",
        "country": "AG",
        "startRow": start_row
    }

    response = requests.get(base_url, headers=headers, params=params)
    soup = BeautifulSoup(response.text, "html.parser")

    table = soup.find("table", class_="restable")
    if not table:
        break

    rows = table.find_all("tr")[1:]
    if not rows:
        break

    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 3:
            place_link = cols[1].find("a")
            state = place_link.get_text(strip=True) if place_link else ""

            raw_text = cols[2].get_text(strip=True)
            parts = raw_text.split(",")
            country = parts[0].strip() if len(parts) > 0 else ""
            station = parts[1].strip() if len(parts) > 1 else ""

            if country == "Antigua and Barbuda":
                all_data.append({
                    "Country": country,
                    "State": state,
                    "Station": station,
                    "Postal Code": state
                })

    next_link = soup.find("a", string="next >")
    if not next_link:
        break

    start_row += 50
    time.sleep(1)

df = pd.DataFrame(all_data, columns=["Country", "State", "Station", "Postal Code"])

folder_path = r"C:\Users\TUKARAM\OneDrive\Desktop\Machine Learning Case Study\Tukaram_Task"
os.makedirs(folder_path, exist_ok=True)
output_path = os.path.join(folder_path, "Antigua_and_Barbuda_GeoNames.xlsx")
df.to_excel(output_path, index=False)

print("GeoNames_Data saved successfully")

del df
del all_data
del soup
del response
gc.collect()
