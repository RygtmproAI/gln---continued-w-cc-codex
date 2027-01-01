import Reconstruction

/-!
Two separate inference tests. Only the first one uses the gln definitions.
The second is conditional algebra for an independently assumed expansion law.
-/
open GaussianFoundations Reconstruction
namespace SideBySide

theorem same_distances_different_labels {L : Lin} [World L] {Z : Flow}
    {π : Primes Z} (c : Code L π) {r s : ℝ} (different : r ≠ s) (z w : Z) :
    dist ((shift c (Z.real r)).A z) ((shift c (Z.real r)).A w) =
      dist ((shift c (Z.real s)).A z) ((shift c (Z.real s)).A w) ∧
    (shift c (Z.real r)).A z ≠ (shift c (Z.real s)).A z :=
  ⟨(same_geometry c r z w).2.trans (same_geometry c s z w).2.symm,
    fun h => different ((anchor c z r s).mp h)⟩

/-- Squared expansion rate, divided by the squared present-day rate.
Physical assumptions are spatial flatness, matter and a cosmological constant.
The input z is redshift and m is the present matter fraction. -/
noncomputable def ratio (z m : ℝ) : ℝ := m * (1 + z)^3 + (1 - m)

theorem today (a b : ℝ) : ratio 0 a = ratio 0 b := by
  unfold ratio
  ring

theorem recover_fraction {z : ℝ} (positive : 0 < z) (m : ℝ) :
    (ratio z m - 1) / ((1 + z)^3 - 1) = m := by
  have d : 0 < (1 + z)^3 - 1 := by
    rw [show (1 + z)^3 - 1 = 3*z + 3*z^2 + z^3 by ring]
    positivity
  apply (div_eq_iff d.ne').2
  unfold ratio
  ring

theorem separate_at_redshift {z a b : ℝ} (positive : 0 < z)
    (equal : ratio z a = ratio z b) : a = b := by
  calc
    a = (ratio z a - 1) / ((1 + z)^3 - 1) := (recover_fraction positive a).symm
    _ = (ratio z b - 1) / ((1 + z)^3 - 1) := by rw [equal]
    _ = b := recover_fraction positive b

end SideBySide
#print axioms SideBySide.same_distances_different_labels
#print axioms SideBySide.today
#print axioms SideBySide.recover_fraction
#print axioms SideBySide.separate_at_redshift
