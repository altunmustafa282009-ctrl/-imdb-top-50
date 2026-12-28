import requests
from bs4 import BeautifulSoup

url = "https://www.imdb.com/chart/top/"

headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

filmler = soup.select("li.ipc-metadata-list-summary-item")[:50]

if not filmler:
    print("Film bilgileri alınamadı.")

for film in filmler:
    ad = film.select_one("h3.ipc-title__text")
    bilgiler = film.select(".cli-title-metadata-item")
    puan = film.select_one(".ipc-rating-star--rating")

    if ad and bilgiler and puan:
        print(f"{ad.get_text(strip=True)} | "
              f"Yıl: {bilgiler[0].get_text(strip=True)} | "
              f"Puan: {puan.get_text(strip=True)}")
