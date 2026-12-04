class Vehicule:
    def __init__(self,marque,vitesse_max):
        self.marque=marque
        self.vitesse_max=vitesse_max

    def info(self):
        return f"Marque : {self.marque}, vitesse:{self.vitesse_max} km/h"
    
class Voiture(Vehicule):
    def __init__(self,marque,vitesse_max, nb_portes):
        super().__init__(marque,vitesse_max)
        self. nb_portes= nb_portes
    def info(self):
        return super().info() + f", portes : {self.nb_portes}"

class Moto(Vehicule):
    def __init__(self,marque,vitesse_max,type_moto):
        super().__init__(marque,vitesse_max)
        self. type_moto=type_moto   
    def info(self):
         return super().info() + f", type moto: {self.type_moto}"  


Vehicule=[Voiture("Dacia",180,5),Voiture("Renault", 200, 3), Moto("Yamaha", 250, "sport")] 
for v in Vehicule:
     print(v.info())     