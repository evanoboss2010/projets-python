class Personnage: 
    def __init__(self, nom , pdv , arme):
        self.nom = nom
        self.pdv = pdv
        self.arme = arme 
    
    def presentation(self):
        print("je m'apelle " + self.nom + " j'ai " + str(self.pdv) + "points de vie " + "j'utilise cela comme arme : " + self.arme)
    def attaquer(self , cible):
        cible.subir_degats(30)
        print(self.nom + " attaque " + cible.nom)
    def subir_degats(self, degats):
        self.pdv -= degats        
        print(self.nom + " subit " + str(degats) + " pv restant: " + str(self.pdv))  
        
        

destroyer = Personnage("destroyer", 350 , "grande masse")
slashed = Personnage("slashed" , 150 , "dents")

while slashed.pdv > 0 and destroyer.pdv > 0:
    destroyer.attaquer(slashed)
    slashed.attaquer(destroyer)
if slashed.pdv <= 0 :
    print("destroyer win !")
            
    print("slashed win !")