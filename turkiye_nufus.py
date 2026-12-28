import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/List_of_cities_in_Turkey"

headers = {"User-Agent": "StudentPythonProject/1.0"}

response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

tablolar = soup.select("table.wikitable")

for tablo in tablolar:
    satirlar = tablo.select("tr")
    basliklar = satirlar[0].get_text(" ", strip=True)

    if basliklar == "Rank City Population":
        print("Türkiye'nin En Kalabalık 10 Şehri")
        print("-" * 40)

        for satir in satirlar[1:11]:
            bilgiler = satir.find_all(["td", "th"])

            if len(bilgiler) >= 3:
                sira = bilgiler[0].get_text(strip=True)
                sehir = bilgiler[1].get_text(strip=True)
                nufus = bilgiler[2].get_text(strip=True)

                print(f"{sira}. {sehir} - {nufus}")
        break
else:
    print("Nüfus tablosu bulunamadı.")
