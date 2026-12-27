import json

texte = '{"nom": "Islam", "ville": "Setif", "age": 20}'

utilisateur = json.loads(texte)

print("Nom:", utilisateur["nom"])
print("Ville:", utilisateur["ville"])
print("Age:", utilisateur["age"])
