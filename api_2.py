import requests

url = "https://api.github.com/users/octocat"

reponse = requests.get(url)

donnees = reponse.json()

print("Login:", donnees["login"])
print("Nom:", donnees["name"])
print("Profil:", donnees["html_url"])

