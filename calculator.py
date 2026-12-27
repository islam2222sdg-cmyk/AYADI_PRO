while True:
    print("\n===== AYADI CALCULATOR =====")
    print("1. Addition")
    print("2. Soustraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Quitter")

    choix = input("Choisir: ")

    if choix == "5":
        print("Merci! A bientot.")
        break

    elif choix in ["1", "2", "3", "4"]:
        a = float(input("Numero 1: "))
        b = float(input("Numero 2: "))

        if choix == "1":
            print("Resultat:", a + b)
        elif choix == "2":
            print("Resultat:", a - b)
        elif choix == "3":
            print("Resultat:", a * b)
        elif choix == "4":
            if b != 0:
                print("Resultat:", a / b)
            else:
                print("Erreur: Division par zero")

    else:
        print("Choix invalide!")
