import json

utilisateur = {
    "nom": "Islam",
    "ville": "Setif",
    "hobby": "Gaming"
}

with open("utilisateur.json", "w") as fichier:
    json.dump(utilisateur, fichier, indent=4)

print("Donnees tsajlou!")

