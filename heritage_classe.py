class Personnage:
    def __init__(self, nom, pdv):
        self.nom = nom
        self.pdv = pdv


class Mage(Personnage):
    def __init__(self, nom , pdv ,mana ):
        super().__init__(nom, pdv)
        self.mana = mana 

    def lancer_sort(self, cible):
        self.mana -= 10
        print(self.nom + " lance un sort , mana restant: " + str(self.mana))
        cible.pdv -= 30

class Guerrier(Personnage):
    def __init__(self, nom, pdv, force):
        super().__init__(nom, pdv)
        self.force = force

    def frapper(self, cible):
        print(self.nom + " frappe avec " + str(self.force) + " de puissance !!")
        cible.pdv -= 30
M = Mage("abracadabra" , 220 , 300)
G = Guerrier("marout" , 300 ,20)

while M.pdv > 0 and G.pdv > 0:
    G.frapper(M)
    M.lancer_sort(G)

if M.pdv <= 0:
    print(G.nom + " a gagné ! PV restants : " + str(G.pdv))
else:
    print(M.nom + " a gagné ! PV restants : " + str(M.pdv))