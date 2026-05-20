age_valide = False
while not age_valide:
    try:
        age = int(input("Quel âge as-tu ? "))
        age_valide = True
    except ValueError:
        print("Ce n'est pas un nombre, réessaie !")

print("Tu as " + str(age) + " ans !")