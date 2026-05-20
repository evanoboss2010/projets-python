import json
import random

with open("joueurs.json", "r") as fichier:
    joueurs = json.load(fichier)


choisi = 0
while choisi == 0 :
    choix = input("bienvenu dans le menu , 1-Afficher / 2-Ajouter / 3-Supprimer / 4-Quitter : ")
    if choix == "1":
        choisi = 0
        for joueur in joueurs :
            print(joueur["nom"] + " : " + str(joueur["pdv"]) + " niveau : " + str(joueur["niveau"]))


            
    elif choix == "2":
        nj_nom = input("quel est son nom ?")  
        try:
            nj_pdv = int(input("combien a il de points de vie ?"))
            nj_att = random.randint(10, 55)
            nj_stats = {"nom": nj_nom, "pdv": nj_pdv, "niveau": 1, "attaque": nj_att}
            joueurs.append(nj_stats)
            print("joueur rajouté")
            with open("joueurs.json", "w") as fichier:
                json.dump(joueurs, fichier)
        except ValueError:
            print("Ce n'est pas un nombre, joueur non ajouté !")



    elif choix == "3":
        choisi = 0
        nom_cherche = input("quel joueur tu cherche ?")
        trouve = False
        for joueur in joueurs:
            if joueur["nom"] == nom_cherche:
                joueurs.remove(joueur)
                trouve = True
                print("Joueur supprimé !")
                with open("joueurs.json", "w") as fichier:
                    json.dump(joueurs, fichier)

        if not trouve:
            print("Joueur introuvable !")



    elif choix == "4":
        choisi = 1
        print("d'accord , a la prochaine ")
        

with open("joueurs.json", "w") as fichier:
    json.dump(joueurs, fichier)
