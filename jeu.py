class Personnage:
    def __init__(self, nom, vie):
        self.nom = nom
        self.vie = vie

    def est_vivant(self):
        return self.vie > 0

    def recevoir_degats(self, degats):
        self.vie = max(0, self.vie - degats)

    def attaquer(self, cible):
        degats = 10
        cible.recevoir_degats(degats)
        print(f"{self.nom} attaque {cible.nom} (attaque de base) et inflige {degats} dégâts.")


class Guerrier(Personnage):
    def __init__(self, nom, vie, force):
        super().__init__(nom, vie)
        self.force = force

    def attaquer(self, cible):
        degats = 10 + self.force
        cible.recevoir_degats(degats)
        print(f"{self.nom} frappe {cible.nom} avec sa force et inflige {degats} dégâts.")


class Mage(Personnage):
    def __init__(self, nom, vie, mana):
        super().__init__(nom, vie)
        self.mana = mana

    def attaquer(self, cible):
        if self.mana >= 10:
            self.mana -= 10
            degats = 25
            cible.recevoir_degats(degats)
            print(
                f"{self.nom} lance un sort sur {cible.nom} (-10 mana, {self.mana} restants) "
                f"et inflige {degats} dégâts."
            )
        else:
            print(f"{self.nom} n'a plus assez de mana ({self.mana}) !")
            super().attaquer(cible)


def combat(p1, p2):
    tour = 1
    print("=== DÉBUT DU COMBAT ===")
    while p1.est_vivant() and p2.est_vivant():
        print(f"\n--- Tour {tour} ---")

        p1.attaquer(p2)
        print(f"Vie de {p2.nom} : {p2.vie}")
        if not p2.est_vivant():
            break

        p2.attaquer(p1)
        print(f"Vie de {p1.nom} : {p1.vie}")

        tour += 1

    print("\n=== FIN DU COMBAT ===")
    gagnant = p1 if p1.est_vivant() else p2
    print(f"Le gagnant est {gagnant.nom} avec {gagnant.vie} points de vie restants !")


if __name__ == "__main__":
    nom_guerrier = input("Nom du guerrier : ")
    vie_guerrier = int(input("Points de vie du guerrier : "))
    force_guerrier = int(input("Force du guerrier : "))

    nom_mage = input("Nom du mage : ")
    vie_mage = int(input("Points de vie du mage : "))
    mana_mage = int(input("Mana du mage : "))

    guerrier = Guerrier(nom_guerrier, vie_guerrier, force_guerrier)
    mage = Mage(nom_mage, vie_mage, mana_mage)

    combat(guerrier, mage)