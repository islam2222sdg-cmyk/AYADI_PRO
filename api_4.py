import requests

nom = input("Dkhel username GitHub: ")

url = f"https://api.github.com/users/{nom}"

try:
    reponse = requests.get(url, timeout=10)
    reponse.raise_for_status()

    donnees = reponse.json()

    print("Login:", donnees["login"])
    print("Nom:", donnees["name"])
    print("Followers:", donnees["followers"])
    print("Public repos:", donnees["public_repos"])

except requests.exceptions.HTTPError:
    print("Utilisateur mawjoudch!")

except requests.exceptions.RequestException:
    print("Erreur de connexion!")
