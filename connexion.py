import requests

reponse = requests.get("https://api.github.com")

print("Code de reponse:")
print(reponse.status_code)

print("Connexion reussie!")
