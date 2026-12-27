class Animal:
    def parler(self):
        print("L'animal fait un son")


class Chien(Animal):
    def parler(self):
        print("Le chien aboie")


class Chat(Animal):
    def parler(self):
        print("Le chat miaule")


animal1 = Chien()
animal2 = Chat()

animal1.parler()
animal2.parler()
