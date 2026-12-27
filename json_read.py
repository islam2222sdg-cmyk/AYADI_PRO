import json

with open("utilisateur.json", "r") as fichier:
    utilisateur = json.load(fichier)

print("Nom:", utilisateur["nom"])
print("Ville:", utilisateur["ville"])
print("Hobby:", utilisateur["hobby"])
