import json
from serpion import SerpionClient, SerpionError

# Ücretsiz 100 kredi ve anahtar için: https://serpion.space
client = SerpionClient(api_key="srp_live_5a222b34cbb5a62a11632e38a7466127f25298cc")

try:
    # 1. Google Arama Örneği
    data = client.search(
        q="galatasaray",
        pages=1,
        gl="tr",
        hl="tr",
        location="Istanbul"
    )

    # 2. Google Haritalar Örneği
    maps_data = client.maps(q="kebapçı", location="Istanbul", limit=5)

    # Sadece JSON çıktısını TXT dosyasına kaydet
    cikti = {
        "search_results": data,
        "maps_results": maps_data
    }

    with open("sonuclar.txt", "w", encoding="utf-8") as f:
        f.write(json.dumps(cikti, ensure_ascii=False, indent=2))

    print("Sonuçlar 'sonuclar.txt' dosyasına kaydedildi.")

except SerpionError as e:
    print(f"API Hatası ({e.status_code}): {e.message}")