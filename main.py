import requests

url = "https://www.voyagespirates.fr"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0"
}

response = requests.get(url, headers=headers, timeout=10)

print("Code :", response.status_code)
print("Taille de la page :", len(response.text), "caractères")