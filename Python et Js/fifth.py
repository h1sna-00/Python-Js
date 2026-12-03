class Forme:
    def __init__(self,nom):
        self.nom=nom

    def  aire(self):
        return 0
    
    def  perimetre(self):
            return 0
    
    def afficher(self):
         print(f"{self.nom} : aire = {self.aire()}, périmètre = {self.perimetre()}")

class Rectangle(Forme):
     def __init__(self,longueur,largeur):
          super().__init__("Rectangle")
          self.longueur=longueur
          self.largeur=largeur
     def aire(self):
          return self.longueur * self.largeur
     def perimetre(self):
          return 2 * (self.longueur + self.largeur)
     
class Carre(Forme):
     def __init__(self,cote):
          super().__init__("Carre")
          self.cote=cote
     def aire(self):
          return self.cote * self.cote
     def perimetre(self):
          return 4 * self.cote

class Cercle(Forme):
     def __init__(self,rayon):
          super().__init__("Cercle")
          self.rayon=rayon
     def aire(self):
          return 3.14* self.rayon**2
     def perimetre(self):
          return 2 * 3.14 * self.rayon

     
formes = [Rectangle(5,3), Carre(9) , Cercle(4)]   
for f in formes:
     f.afficher() 