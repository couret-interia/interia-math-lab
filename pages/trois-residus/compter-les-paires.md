<!--
author: ChatGPT pour Couret–Unification, d’après la prépublication d’Alexandre Couret
version: 1.0.0
language: fr
comment: Trois exercices corrigés pour distinguer dessins, profils et paires dans une table de combinatoire.
-->

# Vingt dessins, sept profils, vingt-deux paires

Sur un cadran à six cases numérotées de 0 à 5, on place trois jetons sur des cases différentes. Combien de dessins cela donne-t-il ? Et comment peut-on obtenir **vingt-deux paires** de dessins ayant les mêmes sommes alors qu’on n’a tracé que **vingt dessins** ?

Prévoyez cinq minutes, un crayon et trois jetons. Les exemples reprennent le décompte public des ensembles de trois résidus. Cette activité, ses exercices et ses corrigés ont été rédigés avec ChatGPT à partir de la prépublication d’Alexandre Couret.

## Dessins et profils

Un **dessin** indique les trois cases occupées. Pour le jeu de sommes, choisissez un premier jeton puis un second, avec remise. Additionnez les numéros et gardez le reste modulo six. Le **profil** indique combien des neuf choix ordonnés aboutissent aux cases 0, 1, 2, 3, 4 et 5, dans cet ordre.

Pour le dessin A = {0, 1, 4}, voici les neuf restes.

| Premier jeton | Second sur 0 | Second sur 1 | Second sur 4 |
| --- | ---: | ---: | ---: |
| 0 | 0 | 1 | 4 |
| 1 | 1 | 2 | 5 |
| 4 | 4 | 5 | 2 |

**Quel est le profil de A, en lisant les cases de 0 à 5 ?**

- [( )] (1, 2, 2, 2, 2, 0)
- [(X)] (1, 2, 2, 0, 2, 2)
- [( )] (0, 1, 4)

## Compter les paires dans un groupe

Le profil précédent est aussi celui des dessins B = {0, 2, 5}, C = {1, 3, 4} et D = {2, 3, 5}. Il réunit donc quatre dessins. Pour compter leurs paires, il faut choisir deux dessins distincts. A avec B compte une fois, quel que soit l’ordre où vous les prenez.

**Combien de paires différentes peut-on former avec A, B, C et D ?**

- [( )] 4
- [( )] 12
- [(X)] 6

## Lire une ligne du fichier

Les vingt dessins du cadran à six cases se répartissent en sept profils. Quatre profils réunissent chacun deux dessins. Trois profils réunissent chacun quatre dessins.

| Nombre de dessins dans un profil | Nombre de profils | Paires dans un profil |
| ---: | ---: | ---: |
| 2 | 4 | 1 |
| 4 | 3 | 6 |

Sur ce cadran, ajouter trois à chaque numéro de case donne le **demi-tour** du dessin. Les vingt dessins forment dix paires reliées par un demi-tour. Ces dix paires sont déjà comprises dans le total des paires de même profil.

**Combien de paires ont le même profil sans être reliées par un demi-tour ?**

- [(X)] 12
- [( )] 10
- [( )] 22

## Corrigé et prolongement

1. Dans la grille, 0 apparaît une fois et 3 n’apparaît jamais. Chacun des quatre autres restes apparaît deux fois. Le profil de A est bien (1, 2, 2, 0, 2, 2).
2. Les six paires sont AB, AC, AD, BC, BD et CD. Dans cette liste, AC et BD sont les deux demi-tours. Ce groupe de quatre dessins fournit donc quatre paires supplémentaires.
3. On compte 4 × 2 + 3 × 4 = 20 dessins et 4 × 1 + 3 × 6 = 22 paires. Parmi elles, 22 − 10 = **12** échappent au demi-tour. Un dessin peut appartenir à plusieurs paires.

Pour refaire la vérification à **douze cases**, cherchez la ligne où `modulus` vaut 12 dans le CSV. Vous y trouverez 98 profils de deux dessins et 6 profils de quatre. On compte ainsi 98 + 6 × 6 = 134 paires. Les 110 demi-tours en laissent **24** d’une autre sorte.

[Manipuler les trois cadrans](https://couret-interia.github.io/interia-math-lab/trois-residus/) · [Télécharger les 94 lignes du tableau](https://raw.githubusercontent.com/couret-interia/interia-math-lab/0bd03c296079dc174f6b13479e447d7a64446396/pages/trois-residus/fibres/fibres-3-96.csv) · [Lire la démonstration de comptage](https://couret-interia.github.io/interia-math-lab/trois-residus/fibres/) · [Prépublication d’Alexandre Couret](https://hexagonmath.org/pdf/2611.00676v1)
