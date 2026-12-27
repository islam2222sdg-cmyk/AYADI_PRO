class Personne:
    def __init__(self, nom):
        self.nom = nom

    def afficher(self):
        print("Nom:", self.nom)


class Etudiant(Personne):
    def etudier(self):
        print(self.nom, "etudie Python")


etudiant1 = Etudiant("Islam")

etudiant1.afficher()
etudiant1.etudier()
