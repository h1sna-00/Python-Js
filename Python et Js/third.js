class Personne {
 constructor(nom, age) {
 this.nom = nom;
 this.age = age;
 }
saluer() {
 return "Bonjour, je suis " + this.nom;
 }
}
class Etudiant extends Personne {
       constructor(nom, age, filiere) {
 super(nom, age);
 this.filiere = filiere;
 }
}
const e = new Etudiant("Sara", 20, "Informatique");
console.log(e.saluer());