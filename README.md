# TP6 : Les dataclasses en Python

Travaux pratiques sur le décorateur `@dataclass` : classes d'enregistrement immuables (`frozen`), économes en mémoire (`slots`), validation des données et sérialisation JSON.
Chaque exercice est dans son propre dossier.

## Structure du projet

```
TP6/
├── README.md
├── .gitignore
├── exercice_01/
│   └── livre.py
└── exercice_02/
    ├── film.py
    └── test_film.py
```

## Liste des exercices

| N° | Thème | Concepts | Fichier |
|----|-------|----------|---------|
| 1 | Catalogue de livres | `@dataclass(frozen=True, slots=True)`, `asdict`, `replace`, JSON | `exercice_01/livre.py` |
| 2 | Films | Validation dans `__post_init__`, ordre naturel, `from_json`, tests `unittest` | `exercice_02/film.py`, `test_film.py` |

## Prérequis

- Python 3.10 ou plus récent (`slots=True` dans `@dataclass` n'existe qu'à partir de la 3.10)
- Aucune bibliothèque externe

## Lancer les exercices

```bash
cd exercice_01 && python livre.py
cd exercice_02 && python film.py
```

Tests unitaires de l'exercice 2 :

```bash
cd exercice_02
python -m unittest test_film -v
```

## Détail des exercices

### Exercice 1 : Livre

`Livre` est une dataclass immuable avec `slots`. `to_json()` la sérialise via `asdict`.

```
{"titre": "1984", "auteur": "George Orwell", "annee": 1949, "prix": 9.9}
```

Extensions réalisées :

- `promo(prix_reduit)` : renvoie un nouveau livre (via `dataclasses.replace`), l'original reste inchangé ;
- `Livre.from_json(chaine)` : reconstitue un livre depuis du JSON ;
- `trier_par_prix(livres)` : tri par prix croissant.

### Exercice 2 : Film

`Film` (`titre`, `realisateur`, `annee`, `note`) est immuable (`frozen=True`) et optimisé (`slots=True`).

- `__post_init__` valide les données : titres non vides, année entière, note numérique entre 0 et 10 (les booléens, `None` et `NaN` sont refusés) ;
- `to_json()` renvoie le JSON complet du film ;
- `est_classique()` renvoie `True` si l'année est strictement avant 2000 ;
- ordre naturel par note croissante (`__lt__`), donc `sorted(films)` fonctionne ;
- `Film.from_json(chaine)` ; `favoris_to_json(films)` et `favoris_from_json(chaine)` pour une liste de favoris.

`test_film.py` couvre les cas limites : bornes de la note (0 et 10), valeurs nulles, types invalides, immuabilité, `slots`, JSON invalide ou incomplet, et aller-retour de sérialisation.


