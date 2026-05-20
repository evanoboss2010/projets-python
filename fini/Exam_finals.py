nom = input("quel est ton nom ?")
pdv = int(input("combien de points de vie a tu ?"))
arme = input("quel est ton arme")
def presentation_personages (nom , pdv ,arme):
    print("bienvenue " + nom )
    if pdv > 100:
        print("tu a : " + str(pdv) + " points de vie , tu est resistant !")
    else :
        print("tu a : " + str(pdv) + " points de vie , tu est faible !")
    print("ton arme est un/une : " + arme )

presentation_personages(nom , pdv ,arme)
