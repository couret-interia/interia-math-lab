import Std

/-!
Les trente restes et les paires à distance deux.
Exercice de calcul fini du programme Couret–Unification, décembre 2026.
Le filtre teste seulement la divisibilité par 2, 3 et 5.
-/

namespace RestesJumeaux

def survit (n : Nat) : Bool :=
  n % 2 != 0 && n % 3 != 0 && n % 5 != 0

def departAdmissible (r : Nat) : Bool :=
  survit r && survit (r + 2)

theorem troisRestes :
    (List.range 30).filter departAdmissible = [11, 17, 29] := by
  decide

theorem exempleCompose :
    departAdmissible 119 = true ∧
    119 = 7 * 17 ∧ 121 = 11 * 11 := by
  decide

#eval (List.range 30).filter departAdmissible
#print axioms troisRestes
#print axioms exempleCompose

end RestesJumeaux
