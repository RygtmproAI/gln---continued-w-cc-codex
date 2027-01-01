import Mathlib

/-!
# Which tower is it?

The tower is a polynomial. A lens reads the remainder modulo a power
of a monic polynomial. A size bound lets us invert this observation.
Without a bound, one more layer can hide another answer.
-/

open Polynomial
namespace ToyClock

variable {K : Type*} [Field K] {P : K[X]} (mon : P.Monic)
include mon

/-- A reading recovers every tower below the specified layer limit. -/
theorem recover {f : K[X]} {layers k : ℕ}
    (short : f.natDegree < layers) (deep : layers ≤ k * P.natDegree) :
    f %ₘ (P ^ k) = f := by
  apply (modByMonic_eq_self_iff (mon.pow k)).mpr
  apply lt_of_le_of_lt degree_le_natDegree
  rw [degree_eq_natDegree (mon.pow k).ne_zero, natDegree_pow]
  exact_mod_cast short.trans_le deep

/-- There are distinct towers that look alike at depth k, yet are
distinguishable at k+1. The second tower is explicitly f + P^k. -/
theorem extra_layer (positive : 0 < P.natDegree) (k : ℕ) (f : K[X]) :
    f + P ^ k ≠ f ∧
    (f + P ^ k) %ₘ (P ^ k) = f %ₘ (P ^ k) ∧
    (f + P ^ k) %ₘ (P ^ (k+1)) ≠ f %ₘ (P ^ (k+1)) := by
  have nz := (mon.pow k).ne_zero
  have larger : (P ^ k).natDegree < (P ^ (k+1)).natDegree := by
    rw [natDegree_pow, natDegree_pow, Nat.add_mul, one_mul]
    exact Nat.lt_add_of_pos_right positive
  have stays : P ^ k %ₘ (P ^ (k+1)) = P ^ k := by
    apply (modByMonic_eq_self_iff (mon.pow (k+1))).mpr
    rw [degree_eq_natDegree nz, degree_eq_natDegree (mon.pow (k+1)).ne_zero]
    exact_mod_cast larger
  refine ⟨by simpa using nz, ?_, ?_⟩
  · rw [add_modByMonic, modByMonic_self (mon.pow k), add_zero]
  · rw [add_modByMonic, stays]
    simpa using nz

end ToyClock

#print axioms ToyClock.recover
#print axioms ToyClock.extra_layer
