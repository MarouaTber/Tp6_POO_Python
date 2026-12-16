"""Exercice 2 : Classe Film avec @dataclass (immuable, slots, validation, JSON)."""

from dataclasses import dataclass, asdict
import json
import math


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        """Validation des champs à la création (l'objet étant immuable, on vérifie une fois pour toutes)."""
        for nom_champ in ("titre", "realisateur"):
            valeur = getattr(self, nom_champ)
            if not isinstance(valeur, str):
                raise TypeError(f"{nom_champ} doit être une chaîne (reçu : {type(valeur).__name__}).")
            if not valeur.strip():
                raise ValueError(f"{nom_champ} ne peut pas être vide.")

        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError(f"annee doit être un entier (reçu : {type(self.annee).__name__}).")

        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)):
            raise TypeError(f"note doit être un nombre (reçu : {type(self.note).__name__}).")
        if math.isnan(self.note) or not 0 <= self.note <= 10:
            raise ValueError(f"note doit être comprise entre 0 et 10 (reçu : {self.note}).")
        # Conversion en float : on contourne le « frozen » uniquement ici, dans __post_init__.
        object.__setattr__(self, "note", float(self.note))

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self):
        return self.annee < 2000

    # --- Extensions ---
    def __lt__(self, autre):
        """Ordre naturel : par note croissante (permet sorted(), min(), max())."""
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note

    @classmethod
    def from_json(cls, chaine):
        """Reconstitue un Film depuis une chaîne JSON (ValueError si le JSON est invalide)."""
        donnees = json.loads(chaine)
        if not isinstance(donnees, dict):
            raise ValueError("Le JSON d'un film doit être un objet.")
        try:
            return cls(**donnees)
        except TypeError as e:
            if "argument" in str(e):  # champ manquant ou en trop
                raise ValueError(f"Champs invalides dans le JSON : {e}") from None
            raise


def favoris_to_json(films):
    """Sérialise une liste de films (favoris) en un seul JSON."""
    return json.dumps([asdict(f) for f in films], ensure_ascii=False)


def favoris_from_json(chaine):
    """Recharge une liste de films depuis un JSON produit par favoris_to_json."""
    donnees = json.loads(chaine)
    if not isinstance(donnees, list):
        raise ValueError("Le JSON des favoris doit être une liste.")
    return [Film(**d) for d in donnees]


if __name__ == "__main__":
    film = Film("Inception", "Christopher Nolan", 2010, 8.8)
    print(film)
    print(film.to_json())
    print("Classique ?", film.est_classique())
    print("Classique ?", Film("Casablanca", "Michael Curtiz", 1942, 8.5).est_classique())

    favoris = [film, Film("Casablanca", "Michael Curtiz", 1942, 8.5), Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2)]
    print("Triés par note :", [f.titre for f in sorted(favoris)])
    texte = favoris_to_json(favoris)
    print("Favoris rechargés :", favoris_from_json(texte) == favoris)
