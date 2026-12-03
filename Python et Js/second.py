class Personne:
 def __init__(self, nom, age):
  self.nom = nom
  self.age = age

 def saluer(self):
  return "Bonjour, je suis " + self.nom
 
class Etudiant(Personne):
 def __init__(self, nom, age, filiere):
  super().__init__(nom, age)
  self.filiere = filiere


e = Etudiant("Sara", 20, "Informatique")
print(e.saluer())
print(e.filiere)
