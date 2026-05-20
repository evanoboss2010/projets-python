import json

with open("joueurs.json", "r") as fichier:
    joueurs = json.load(fichier)

if input("bonjour , veux tu supprimer un personage ?oui / non ") == "oui":
    nom_cherche = input("quel joueur tu cherche ?")
    trouve = False
    for joueur in joueurs:
        if joueur["nom"] == nom_cherche:
            joueurs.remove(joueur)
            trouve = True
            print("Joueur supprimé !")

    if not trouve:
        print("Joueur introuvable !")
else :
    print("okay , see ya! :) ")



with open("joueurs.json", "w") as fichier:
    json.dump(joueurs, fichier)