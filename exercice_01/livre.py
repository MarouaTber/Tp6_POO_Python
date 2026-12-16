"""Exercice 1 : Catalogue de livres avec @dataclass (immuable, slots, JSON)."""

from dataclasses import dataclass, asdict, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    # --- Extensions ---
    def promo(self, prix_reduit):
        """Retourne un NOUVEAU livre avec le prix modifié (l'original ne change pas)."""
        return replace(self, prix=prix_reduit)

    @classmethod
    def from_json(cls, chaine):
        """Reconstitue un Livre à partir d'une chaîne JSON."""
        return cls(**json.loads(chaine))


def trier_par_prix(livres):
    """Comparaison des livres selon leur prix, par ordre croissant."""
    return sorted(livres, key=lambda livre: livre.prix)


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    print("--- Extensions ---")
    solde = livre.promo(6.50)
    print("Original :", livre.prix, "| En promo :", solde.prix)

    copie = Livre.from_json(livre.to_json())
    print("Rechargé depuis JSON :", copie, "| égal à l'original :", copie == livre)

    catalogue = [
        Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 7.50),
        livre,
        Livre("Fahrenheit 451", "Ray Bradbury", 1953, 8.20),
    ]
    print("Triés par prix croissant :")
    for l in trier_par_prix(catalogue):
        print(f"  {l.prix:5.2f} € - {l.titre}")

    try:
        livre.prix = 1.0
    except Exception as e:
        print("Modification impossible (frozen) :", type(e).__name__)
