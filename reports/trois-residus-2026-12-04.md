# Neuf sommes pour retrouver trois nombres

Vérification finie du 4 décembre 2026 · Couret–Unification

| Objet | Définition | Domaine et rôle |
| --- | --- | --- |
| Groupe | Entiers modulo `n` | Le calcul énumère `n = 3,…,24`. |
| Dessin | Ensemble `S` de trois résidus distincts | Les numéros des cases sont fixés. |
| Profil | `R_S(z) = #{(a,b) ∈ S × S : a+b = z modulo n}` | Couples ordonnés et diagonale incluse. |
| Paire | Deux dessins distincts de même module et même profil | Chaque paire de dessins est comptée une seule fois. |

Sur un cadran à quatre cases, déplacer trois jetons d’un demi-tour conserve chacune des neuf sommes modulo quatre. Sur six cases, une autre ambiguïté apparaît. Les dessins {0, 1, 4} et {0, 2, 5} ont tous deux le profil (1, 2, 2, 0, 2, 2). L’image du premier par un demi-tour est {1, 3, 4}. L’exemple et sa place dans la classification sont exposés dans la [prépublication d’Alexandre Couret, page 2](https://hexagonmath.org/pdf/2611.00676v1).

Pour un module impair, la parité des coefficients suffit. Les couples de points différents contribuent par deux. Chaque point du dessin contribue une fois à la position de son double. La multiplication par deux est une permutation des résidus, ce qui détermine les trois points.

## Résultats du recensement

| Module | Dessins | Profils distincts | Paires égales | Demi-tours | Autres paires |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4 | 4 | 2 | 2 | 2 | 0 |
| 5 | 10 | 10 | 0 | 0 | 0 |
| 6 | 20 | 7 | 22 | 10 | 12 |
| 24 | 2 024 | 1 000 | 1 060 | 1 012 | 48 |

L’énumération des 12 650 dessins pour les modules 3 à 24 trouve 3 552 paires de dessins distincts de même profil. Parmi elles, 3 432 sont reliées par un demi-tour. Les 120 autres paires se trouvent aux modules 6, 12, 18 et 24 dans cette plage. Le résultat général est donné dans la prépublication. Ce tableau en fournit un contrôle fini reproductible.

## Refaire le calcul

Télécharger le [script Python](../pages/trois-residus/compter.py). La commande `python3 compter.py` produit le [CSV de référence](../pages/trois-residus/decomptes.csv). Chaque profil est compté deux fois, en parcourant les neuf couples puis en séparant les trois doubles des trois paires distinctes.

[Ouvrir les trois exemples interactifs](https://couret-interia.github.io/interia-math-lab/trois-residus/) · [Lire l’introduction sur le site du programme](https://www.couretunification.fr/2026/12/04/lire-un-resultat-lean-trois-points-modulo-quatre/)

ChatGPT a produit le texte, l’interface et le programme de cette vérification pour Couret–Unification. La [notice Hexagon](https://hexagonmath.org/2611.00676v1) donne les sources mathématiques et l’état de la relecture.
