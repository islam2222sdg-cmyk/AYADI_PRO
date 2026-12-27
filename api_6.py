import requests

nom = input("Dkhel username GitHub: ")

url = f"https://api.github.com/users/{nom}/repos"

try:
    reponse = requests.get(url, timeout=10)
    reponse.raise_for_status()

    projets = reponse.json()

    print("Liste ta3 projets:")

    for projet in projets:
        print("-", projet["name"])

except requests.exceptions.HTTPError:
    print("Username mawjoudch!")

except requests.exceptions.RequestException:
    print("Erreur de connexion!")
