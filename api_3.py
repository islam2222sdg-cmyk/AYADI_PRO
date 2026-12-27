import requests

url = "https://api.github.com/users/octocat"

try:
    reponse = requests.get(url, timeout=10)
    reponse.raise_for_status()

    donnees = reponse.json()

    print("Login:", donnees["login"])
    print("API khadma!")

except requests.exceptions.RequestException:
    print("Erreur de connexion!")

except ValueError:
    print("Erreur JSON!")
