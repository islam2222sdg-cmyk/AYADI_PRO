import requests

url = "https://api.github.com"

reponse = requests.get(url)

donnees = reponse.json()

print("Nom ta3 service:")
print(donnees["current_user_url"])

print("API khadma!")

