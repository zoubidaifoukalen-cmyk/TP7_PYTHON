"""Cours sur les fonctions Python : exemples + exercices corrigés."""


# ---------------------------------------------------------------
# 1. Structure de base : def
# ---------------------------------------------------------------
def saluer():
    print("Bonjour depuis une fonction !")
    print("Ravi de te voir")  # exercice : deuxième print


# ---------------------------------------------------------------
# 2. Paramètres
# ---------------------------------------------------------------
def bonjour(prenom):
    print(f"Salut {prenom} !")


def presentation(nom, age):  # mini-challenge
    print(f"Je m'appelle {nom} et j'ai {age} ans")


# ---------------------------------------------------------------
# 3. return
# ---------------------------------------------------------------
def additionner(a, b):
    total = a + b
    return total


# ---------------------------------------------------------------
# 4. Valeurs par défaut
# ---------------------------------------------------------------
def calcul_ttc(prix_ht, taux=0.2):
    prix_ttc = prix_ht * (1 + taux)
    return prix_ttc


def afficher_message(message, prefix="[INFO]"):  # exercice
    print(f"{prefix} {message}")


# ---------------------------------------------------------------
# 5. *args
# ---------------------------------------------------------------
def somme(*args):
    total = 0
    for valeur in args:
        total += valeur
    return total


def produit(*args):  # challenge bonus
    resultat = 1  # renvoie 1 s'il n'y a aucun argument
    for valeur in args:
        resultat *= valeur
    return resultat


# ---------------------------------------------------------------
# 6. Mini-projet : gestion des notes d'une classe
# ---------------------------------------------------------------
def moyenne(notes):
    """Calcule la moyenne d'une liste de notes (retourne 0 si vide)."""
    if not notes:
        return 0
    return sum(notes) / len(notes)


def appliquer_bonus(notes, bonus=1):
    """Renvoie une nouvelle liste avec un bonus, limité à 20."""
    return [min(note + bonus, 20) for note in notes]


def filtrer_notes(notes, seuil):
    """Conserve uniquement les notes >= seuil."""
    return [note for note in notes if note >= seuil]


def min_max(notes):
    """Retourne un tuple (min, max)."""
    if not notes:
        return (None, None)
    return (min(notes), max(notes))


def normaliser(notes, sur=20, base=100):
    """Ramène des notes sur `base` vers une échelle `sur`."""
    return [note * sur / base for note in notes]


def rapport(notes, bonus=1, seuil=12, titre="Rapport des notes"):
    """Génère un rapport texte regroupant les infos principales."""
    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filtrer_notes(notes, seuil)
    note_min, note_max = min_max(notes)

    lignes = [
        f"=== {titre} ===",
        f"Notes originales : {notes}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne bonus : {moyenne(notes_bonus):.2f}",
        f"Note min / max : {note_min} / {note_max}",
        f"Notes >= {seuil} : {notes_valides} (total {len(notes_valides)})",
    ]
    return "\n".join(lignes)


def sauvegarder_rapport(texte, nom_fichier="rapport.txt"):
    """Enregistre le rapport dans un fichier texte."""
    with open(nom_fichier, "w", encoding="utf-8") as f:
        f.write(texte)


# ---------------------------------------------------------------
# Tests
# ---------------------------------------------------------------
if __name__ == "__main__":
    print("--- 1. saluer ---")
    saluer()
    saluer()

    print("\n--- 2. paramètres ---")
    bonjour("Alice")
    bonjour("Mohamed")
    presentation("Alice", 25)
    presentation("Mohamed", 30)

    print("\n--- 3. return ---")
    resultat = additionner(3, 5)
    print("Résultat :", resultat)
    print(type(resultat))

    print("\n--- 4. valeurs par défaut ---")
    print(calcul_ttc(100))
    print(calcul_ttc(100, 0.055))
    print(calcul_ttc(prix_ht=50, taux=0.1))
    afficher_message("Tout va bien")
    afficher_message("Erreur", prefix="[ERREUR]")

    print("\n--- 5. *args ---")
    print(somme(1, 2))
    print(somme(1, 2, 3, 4))
    print(produit(2, 3, 4))
    print(produit())

    print("\n--- 6. mini-projet ---")
    notes = [12, 9, 15, 8, 17, 13, 19, 10]
    print(rapport(notes))
    print()
    print(rapport(notes, bonus=2, seuil=14, titre="Rapport avancé"))
    print()
    print("min_max :", min_max(notes))
    print("normaliser :", normaliser([60, 45, 90]))

    sauvegarder_rapport(rapport(notes))
    print("\nRapport sauvegardé dans rapport.txt")
