import Mathlib.GroupTheory.SpecificGroups.Quaternion

/- The groups have eight elements each. Relabeling preserves five numerical
   readings, but it cannot preserve how the group elements square.
   Only finite group and trace arithmetic are tested here. -/
namespace ShadowSquares
open DihedralGroup QuaternionGroup
abbrev D := DihedralGroup 4
abbrev Q := QuaternionGroup 2

def relabel : D ≃ Q where
  toFun | .r i => .a i | .sr i => .xa i
  invFun | .a i => .r i | .xa i => .sr i
  left_inv g := by cases g <;> rfl
  right_inv g := by cases g <;> rfl

-- The signs for the rotation and the flip, then their product,
-- together with the constant one and the two-dimensional trace.
def parity (i : ZMod 4) : ℤ := if i = 0 ∨ i = 2 then 1 else -1
def traceRot (i : ZMod 4) : ℤ := if i = 0 then 2 else if i = 2 then -2 else 0
def trD : D → ℤ | .r i => traceRot i | .sr _ => 0
def trQ : Q → ℤ | .a i => traceRot i | .xa _ => 0
def signsD : D → ℤ × ℤ | .r i => (parity i,1) | .sr i => (parity i,-1)
def signsQ : Q → ℤ × ℤ | .a i => (parity i,1) | .xa i => (parity i,-1)

theorem readings (x : D) :
    signsD x = signsQ (relabel x) ∧ trD x = trQ (relabel x) := by
  cases x <;> exact ⟨rfl, rfl⟩

def four (p : ℤ × ℤ) := 1 + p.1 + p.2 + p.1 * p.2
theorem tensorD (x : D) : trD x * trD x = four (signsD x) := by
  cases x <;> rename_i i <;> revert i <;> decide
theorem tensorQ (x : Q) : trQ x * trQ x = four (signsQ x) := by
  cases x <;> rename_i i <;> revert i <;> decide

-- Twice the exterior-square trace for a 2 by 2 matrix A is
-- tr(A)^2 - tr(A^2). The following checks use the integer trace tables above.
def altD (x : D) := trD x * trD x - trD (x*x)
def altQ (x : Q) := trQ x * trQ x - trQ (x*x)
theorem square_sign (x : D) : altD x = 2 * (signsD x).2 := by
  cases x <;> rename_i i <;> revert i <;> decide
theorem quaternion_sign (x : Q) : altQ x = 2 := by
  cases x <;> rename_i i <;> revert i <;> decide

theorem flip (i : ZMod 4) :
    trD (sr i) = trQ (xa i) ∧ altD (sr i) = -2 ∧ altQ (xa i) = 2 := by
  rw [square_sign, quaternion_sign]
  exact ⟨rfl, rfl, rfl⟩

theorem unique_involution (x : Q) (h : x*x = 1) (hne : x ≠ 1) : x = a 2 := by
  revert h hne
  cases x <;> rename_i i <;> revert i <;> decide

theorem different : ¬ Nonempty (D ≃* Q) := by
  rintro ⟨e⟩
  have image (i : ZMod 4) : e (sr i) = a 2 := by
    apply unique_involution
    · rw [← map_mul, sr_mul_self, map_one]
    · intro h
      have h' : (sr i : D) = r 0 := e.injective (h.trans (map_one e).symm)
      cases h'
  have eq := e.injective ((image 0).trans (image 1).symm)
  exact (by decide : (sr 0 : D) ≠ sr 1) eq

#print axioms tensorD
#print axioms tensorQ
#print axioms flip
#print axioms different
end ShadowSquares
