"""
Nom : Noah Chamoiseau
Groupe : 4567
TP4 | Je de monstres avec Programation Orientée Objet
"""

import random


NOMS_MONSTRES = ["gobelin", "loup", "dragon"]


class Monstre:
    """Représente un monstre avec un nom et une force."""
    def __init__(self, nom, force):
        self.nom = nom
        self.force = force


def creer_monstre_aleatoire():
    """Crée un monstre avec un nom et une force choisis au hasard."""
    nom = random.choice(NOMS_MONSTRES)
    force = random.randint(1, 8)
    return Monstre(nom, force)


class Heros:
    """Représente le héros et gère ses points de vie."""
    def __init__(self):
        self.pv = 20
        self.tour = 0
        self.monstres_vaincus = 0
        self.monstres_evites = 0
        self.defaites = 0

    def combattre(self):
        """Fait combattre le héros contre un monstre."""
        win = random.randint(False, True)
        if win:
            print("Vous avez gagné")
            self.pv += 1
            self.monstres_vaincus += 1
        else:
            print(f"Vous avez perdu... -{monstre.force} PV")
            self.pv -= monstre.force
            self.defaites += 1

    def eviter(self):
        """Le héros évite le monstre et subit une pénalité fixe."""
        self.pv -= 2
        self.monstres_evites += 1

    def afficher_etat(self):
        """Affiche les PV actuels et le numéro du tour."""
        print(f"Vous avez {self.pv} PV et nous sommes au tour {self.tour}.")

    def est_vivant(self):
        """Retourne True si le héros a encore des PV."""
        return self.pv > 0


def afficher_regles():
    """Affiche les règles du jeu."""
    print("Vous commencez la partie avec 20 points de vie (PV)."
          "La partie se termine immédiatement en défaite si vos PV atteignent 0 ou moins.\n"
          "À chaque tour, un nouveau monstre apparaît et vous devez choisir une des actions suivantes :\n"
          "Combattre le monstre : \nle combat peut se solder par votre victoire ou votre défaite. "
          "En cas de victoire, vous gagnez un certain nombre de PV (1 PV).\n"
          "En cas de défaite, vous perdez un certain nombre de PV, lié à la force du monstre généré aléatoirement.\n"
          "Les goblins sont les moins forts, les loups semi-forts, et les dragons les plus forts\n"
          "Éviter le monstre : \nle combat n'a pas lieu, mais vous perdez tout de même une "
          "pénalité fixe de points de vie (2 PV), pour représenter le risque pris en fuyant.\n"
          "Afficher les règles du jeu :\nvous pouvez aussi demander à revoir les règles en tout "
          "temps avant de faire son choix.\n"
          "Cette action n'a aucun effet sur vos PV et ne fait pas avancer le tour."
          "Défaite : vos PV atteignent 0 ou moins.\n"
          "Victoire : vous survivez 10 tours, ou vaincquez un certain nombre de monstres. (8)")


hero = Heros()


while hero.est_vivant() and hero.tour < 10:
    monstre = creer_monstre_aleatoire()
    print(f"Il y a un {monstre.nom}")
    choix = input("Combattre, éviter ou règles ? ")
    if choix == "combattre":
        hero.combattre()
        hero.tour += 1
    elif choix == "éviter":
        hero.eviter()
        hero.tour += 1
    elif choix == "règles":
        afficher_regles()
    hero.afficher_etat()
    potion = random.randint(1, 15)
    if potion == 1:
        force_potion = random.randint(2, 6)
        print(f"\nVous avez trouvé une potion! Elle vous ajoute {force_potion} PV!\n")
        hero.pv += force_potion

if hero.est_vivant():
    print(f"Vous avez gagné! Vous avez tué {hero.monstres_vaincus} monstre(s). Bravo!")
else:
    print(f"Vous avez perdu... Vous avez survécu {hero.tour} tours et avez tué {hero.monstres_vaincus} monstre(s).")
