import requests

url = "https://api.github.com"

reponse = requests.get(url)

print("Code:", reponse.status_code)
