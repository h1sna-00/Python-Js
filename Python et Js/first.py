class Animal:
 def __init__(self, nom):
   self.nom = nom

 def parler(self):
   return "..."
 
 def presenter(self):
   return self.nom + " dit " + self.parler()
 
class Chien(Animal):
 def parler(self):
  return "Ouaf !"
 
class Poisson(Animal):
 pass

print(Chien("Rex").presenter())
print(Poisson("Nemo").presenter())
print(isinstance(Chien("Rex"), Animal))
