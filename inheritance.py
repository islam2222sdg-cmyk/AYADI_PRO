class Animal:
    def __init__(self, nom):
        self.nom = nom

    def manger(self):
        print(self.nom, "mange")


class Chien(Animal):
    def aboyer(self):
        print(self.nom, "aboie")


chien1 = Chien("Rex")

chien1.manger()
chien1.aboyer()
