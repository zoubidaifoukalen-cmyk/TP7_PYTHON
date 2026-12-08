"""Lab 6 refait avec des fonctions : rapport, gardes, normalisation, catégories."""


# ---------------------------------------------------------------
# Fonctions de base
# ---------------------------------------------------------------
def moyenne(notes):
    """Moyenne d'une liste (0 si la liste est vide : garde)."""
    if not notes:
        return 0
    return sum(notes) / len(notes)


def min_max(notes):
    """Retourne un tuple (min, max). (None, None) si la liste est vide."""
    if not notes:
        return (None, None)
    return (min(notes), max(notes))


def normaliser(notes, sur=20, base=100):
    """Ramène des notes exprimées sur `base` vers une échelle `sur`.

    normaliser([60, 45, 90])                 -> notes sur 20
    normaliser([12, 15], sur=100, base=20)   -> notes sur 100
    """
    if base <= 0:
        raise ValueError("base doit être strictement positive")
    return [note * sur / base for note in notes]


def appliquer_bonus(notes, bonus=1, maximum=20):
    """Nouvelle liste avec un bonus, plafonnée à `maximum`."""
    return [min(note + bonus, maximum) for note in notes]


def filtrer_notes(notes, seuil):
    """Conserve uniquement les notes >= seuil."""
    return [note for note in notes if note >= seuil]


# ---------------------------------------------------------------
# Amélioration : catégories
# ---------------------------------------------------------------
def categorie(note, seuil_validation=12, seuil_rattrapage=8):
    """Classe une note : validation, rattrapage ou échec."""
    if note >= seuil_validation:
        return "validation"
    if note >= seuil_rattrapage:
        return "rattrapage"
    return "échec"


def classer_etudiants(etudiants, seuil_validation=12, seuil_rattrapage=8):
    """Regroupe les étudiants par catégorie.

    etudiants : dict {"Alice": 15, "Bob": 9, ...}
    """
    groupes = {"validation": [], "rattrapage": [], "échec": []}
    for nom, note in etudiants.items():
        groupes[categorie(note, seuil_validation, seuil_rattrapage)].append(nom)
    return groupes


# ---------------------------------------------------------------
# Rapport
# ---------------------------------------------------------------
def rapport(notes, bonus=1, seuil=12, titre="Rapport des notes"):
    """Génère un rapport texte (gère aussi la liste vide)."""
    if not notes:
        return f"=== {titre} ===\nAucune note à analyser."

    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filtrer_notes(notes, seuil)
    note_min, note_max = min_max(notes)
    notes_sur_100 = normaliser(notes, sur=100, base=20)

    lignes = [
        f"=== {titre} ===",
        f"Notes originales : {notes}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Notes sur 100 : {notes_sur_100}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne bonus : {moyenne(notes_bonus):.2f}",
        f"Min / Max : {note_min} / {note_max}",
        f"Notes >= {seuil} : {notes_valides} (total {len(notes_valides)})",
    ]
    return "\n".join(lignes)


def rapport_categories(etudiants):
    """Rapport texte des catégories d'étudiants."""
    groupes = classer_etudiants(etudiants)
    lignes = ["=== Catégories ==="]
    for nom_cat, noms in groupes.items():
        lignes.append(f"{nom_cat.capitalize()} ({len(noms)}) : {', '.join(noms) or '-'}")
    return "\n".join(lignes)


def sauvegarder_rapport(texte, nom_fichier="rapport.txt"):
    """Enregistre le rapport dans un fichier texte."""
    with open(nom_fichier, "w", encoding="utf-8") as f:
        f.write(texte)


# ---------------------------------------------------------------
# Programme principal : vérifications et tests des gardes
# ---------------------------------------------------------------
if __name__ == "__main__":
    notes = [12, 9, 15, 8, 17, 13, 19, 10]

    print(rapport(notes))
    # Vérification de cohérence : 103 / 8 = 12.875
    assert abs(moyenne(notes) - sum(notes) / len(notes)) < 1e-9
    print(f"\nMoyenne cohérente : {moyenne(notes):.2f}")

    print("\n--- Test des gardes ---")
    notes_plus = notes + [14, 6]  # ajout de notes
    print(f"Avec 2 notes de plus : moyenne = {moyenne(notes_plus):.2f}")
    print("Liste vide :", moyenne([]), min_max([]))
    print(rapport([]))

    print("\n--- Normalisation ---")
    print("Sur 100 -> sur 20 :", normaliser([60, 45, 90]))
    print("Sur 20 -> sur 100 :", normaliser([12, 15], sur=100, base=20))

    print("\n--- Catégories ---")
    etudiants = {
        "Alice": 15, "Mohamed": 9, "Sara": 7,
        "Youssef": 12, "Lina": 19, "Karim": 8,
    }
    print(rapport_categories(etudiants))

    contenu = rapport(notes) + "\n\n" + rapport_categories(etudiants)
    sauvegarder_rapport(contenu)
    print("\nRapport sauvegardé dans rapport.txt")
