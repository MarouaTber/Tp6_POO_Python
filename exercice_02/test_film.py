"""Tests unitaires pour film.py (lancer : python -m unittest test_film -v)."""

import json
import unittest
from dataclasses import FrozenInstanceError

from film import Film, favoris_from_json, favoris_to_json


class TestCreation(unittest.TestCase):
    def test_creation_valide(self):
        f = Film("Inception", "Christopher Nolan", 2010, 8.8)
        self.assertEqual((f.titre, f.realisateur, f.annee, f.note), ("Inception", "Christopher Nolan", 2010, 8.8))

    def test_note_entiere_convertie_en_float(self):
        f = Film("A", "B", 2000, 7)
        self.assertIsInstance(f.note, float)
        self.assertEqual(f.note, 7.0)

    def test_bornes_de_la_note_acceptees(self):
        self.assertEqual(Film("A", "B", 2000, 0).note, 0.0)
        self.assertEqual(Film("A", "B", 2000, 10).note, 10.0)

    def test_note_hors_bornes(self):
        for note in (-0.1, 10.1, 100, -5, float("nan"), float("inf")):
            with self.subTest(note=note):
                with self.assertRaises(ValueError):
                    Film("A", "B", 2000, note)


class TestValeursInvalides(unittest.TestCase):
    def test_valeurs_nulles(self):
        with self.assertRaises(TypeError):
            Film(None, "B", 2000, 5)
        with self.assertRaises(TypeError):
            Film("A", None, 2000, 5)
        with self.assertRaises(TypeError):
            Film("A", "B", None, 5)
        with self.assertRaises(TypeError):
            Film("A", "B", 2000, None)

    def test_chaines_vides(self):
        with self.assertRaises(ValueError):
            Film("", "B", 2000, 5)
        with self.assertRaises(ValueError):
            Film("A", "   ", 2000, 5)

    def test_types_invalides(self):
        with self.assertRaises(TypeError):
            Film(123, "B", 2000, 5)
        with self.assertRaises(TypeError):
            Film("A", "B", "2000", 5)
        with self.assertRaises(TypeError):
            Film("A", "B", 2000.5, 5)
        with self.assertRaises(TypeError):
            Film("A", "B", 2000, "8")
        with self.assertRaises(TypeError):
            Film("A", "B", True, 5)   # un booléen n'est pas une année valide
        with self.assertRaises(TypeError):
            Film("A", "B", 2000, True)


class TestImmuabiliteEtSlots(unittest.TestCase):
    def setUp(self):
        self.film = Film("Inception", "Christopher Nolan", 2010, 8.8)

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 1.0

    def test_pas_de_nouvel_attribut(self):
        # Selon la version de Python, un frozen+slots lève AttributeError, FrozenInstanceError
        # ou TypeError (particularité connue de CPython) : l'essentiel est que ce soit refusé.
        with self.assertRaises((AttributeError, FrozenInstanceError, TypeError)):
            self.film.autre = "x"

    def test_slots_sans_dict(self):
        self.assertFalse(hasattr(self.film, "__dict__"))

    def test_hashable_et_egalite(self):
        meme = Film("Inception", "Christopher Nolan", 2010, 8.8)
        self.assertEqual(self.film, meme)
        self.assertEqual(len({self.film, meme}), 1)


class TestMethodes(unittest.TestCase):
    def test_est_classique(self):
        self.assertTrue(Film("A", "B", 1999, 5).est_classique())
        self.assertTrue(Film("A", "B", 1942, 5).est_classique())
        self.assertFalse(Film("A", "B", 2000, 5).est_classique())  # limite : 2000 n'est pas avant 2000
        self.assertFalse(Film("A", "B", 2010, 5).est_classique())

    def test_to_json(self):
        f = Film("Amélie", "Jean-Pierre Jeunet", 2001, 8.3)
        self.assertEqual(json.loads(f.to_json()),
                         {"titre": "Amélie", "realisateur": "Jean-Pierre Jeunet", "annee": 2001, "note": 8.3})
        self.assertIn("Amélie", f.to_json())  # ensure_ascii=False

    def test_ordre_naturel_par_note(self):
        a, b, c = Film("A", "X", 2000, 9), Film("B", "X", 2000, 3), Film("C", "X", 2000, 6)
        self.assertEqual([f.titre for f in sorted([a, b, c])], ["B", "C", "A"])
        self.assertTrue(b < c)
        self.assertEqual(max([a, b, c]), a)

    def test_comparaison_avec_autre_type(self):
        with self.assertRaises(TypeError):
            Film("A", "B", 2000, 5) < 5


class TestFromJson(unittest.TestCase):
    def test_aller_retour(self):
        f = Film("Inception", "Christopher Nolan", 2010, 8.8)
        self.assertEqual(Film.from_json(f.to_json()), f)

    def test_json_invalide(self):
        with self.assertRaises(ValueError):
            Film.from_json("ceci n'est pas du json")

    def test_json_pas_un_objet(self):
        with self.assertRaises(ValueError):
            Film.from_json("[1, 2, 3]")

    def test_champ_manquant(self):
        with self.assertRaises(ValueError):
            Film.from_json('{"titre": "A", "realisateur": "B", "annee": 2000}')

    def test_champ_en_trop(self):
        with self.assertRaises(ValueError):
            Film.from_json('{"titre": "A", "realisateur": "B", "annee": 2000, "note": 5, "x": 1}')

    def test_valeur_invalide_dans_le_json(self):
        with self.assertRaises(ValueError):
            Film.from_json('{"titre": "A", "realisateur": "B", "annee": 2000, "note": 42}')


class TestFavoris(unittest.TestCase):
    def test_aller_retour(self):
        favoris = [Film("A", "X", 1990, 7.5), Film("B", "Y", 2015, 6)]
        self.assertEqual(favoris_from_json(favoris_to_json(favoris)), favoris)

    def test_liste_vide(self):
        self.assertEqual(favoris_from_json(favoris_to_json([])), [])

    def test_json_pas_une_liste(self):
        with self.assertRaises(ValueError):
            favoris_from_json('{"titre": "A"}')


if __name__ == "__main__":
    unittest.main()
