import random


class personnages:
    def __init__(self, nom, pv, attaque, arme):
        self.nom = nom
        self.pv = pv
        self.attaque = attaque
        self.arme = arme

    def presentation(self):
        print(
            "tu t'appelles "
            + self.nom
            + " tu as "
            + str(self.pv)
            + " points de vie "
            + "tu utilises cela comme arme : "
            + self.arme
            + " et tu infliges : "
            + str(self.attaque)
            + " degats"
        )

    def attaquer(self, cible):
        cible.subir_degats(self.attaque)
        print(self.nom + " attaque " + cible.nom)

    def subir_degats(self, degats):
        self.pv -= degats

        if self.pv < 0:
            self.pv = 0

        print(
            self.nom
            + " subit "
            + str(degats)
            + " degats | pv restants : "
            + str(self.pv)
        )


# Ennemi
riwen = personnages("riwen", 260, 25, "epée")

# Création du joueur
nom_joueur = input("quel est ton nom ? ")
pv_joueur = random.randint(0, 300)
attaque_joueur = random.randint(0, 45)
arme_joueur = input("quel est ton arme ? ")

joueur = personnages(nom_joueur, pv_joueur, attaque_joueur, arme_joueur)

joueur.presentation()

# Début du combat
if input("veux tu te battre contre riwen ? (oui/non) ") == "oui":

    while joueur.pv > 0 and riwen.pv > 0:

        print("\n--- Nouveau tour ---")

        # Tour du joueur
        action = input("veux tu attaquer ou te defendre ? ")

        if action == "attaquer":
            joueur.attaquer(riwen)

        elif action == "se defendre":
            print(joueur.nom + " se defend et passe son tour")

        else:
            print("action inconnue")

        # Vérifie si riwen est mort
        if riwen.pv <= 0:
            print("\n" + joueur.nom + " a gagné")
            break

        # Tour de riwen
        riwen.attaquer(joueur)

        # Vérifie si le joueur est mort
        if joueur.pv <= 0:
            print("\nriwen a gagné")
            break
