import unittest

import panier


class TestTotal(unittest.TestCase):
    def test_total_des_articles_du_panier(self):
        self.assertEqual(panier.total(panier.articles()), 6)

    def test_total_liste_donnee(self):
        self.assertEqual(panier.total([("A", 10), ("B", 5)]), 15)

    def test_total_liste_vide(self):
        self.assertEqual(panier.total([]), 0)


if __name__ == "__main__":
    unittest.main()
