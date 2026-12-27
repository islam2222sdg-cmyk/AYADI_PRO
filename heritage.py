class Personne:
    def saluer(self):
        print("Salam!")

class Etudiant(Personne):
    def etudier(self):
        print("Ana net3alem Python")

etudiant1 = Etudiant()

etudiant1.saluer()
etudiant1.etudier()
