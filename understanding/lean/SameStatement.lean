import Mathlib

/- Two ways to say that the matrices leave no proper nonzero subspace invariant.
   Only the definition blocks are copied. No challenge theorem is imported.
   The local namespaces keep the definitions separate. -/
set_option autoImplicit false
open Matrix
noncomputable section
namespace SameStatement

namespace Gln
-- constantterm/gln @ 9924a353b, Challenge.lean 19692–19696
variable {Γ k : Type} [Field k] {d : ℕ} (ρ : Γ → Matrix (Fin d) (Fin d) k)

def Stable (V : Submodule k (Fin d → k)) : Prop := ∀ g, ∀ x ∈ V, ρ g *ᵥ x ∈ V

def Simple : Prop := 0 < d ∧ ∀ V, Stable ρ V → V = ⊥ ∨ V = ⊤

-- Challenge.lean 19494–19495
def IsIrreducible {G E : Type} [Group G] [Field E] {n : ℕ} (τ : G →* GL (Fin n) E) : Prop :=
  0 < n ∧ ∀ W : Submodule E (Fin n → E), (∀ g, ∀ v ∈ W, (τ g).val *ᵥ v ∈ W) → W = ⊥ ∨ W = ⊤
end Gln

namespace Oai
-- openai/math @ a2bbc6fd7, lean/ComparatorChallenges/GlobalLanglandsGroup.lean
-- The ambient implicit rank is introduced at 150 and 184. Lines 302 and 308–311 follow.
variable {n : ℕ}
abbrev GLC (n : ℕ) := (Matrix (Fin n) (Fin n) ℂ)ˣ

def Irreducible {G : Type} [Group G] (ρ : G →* GLC n) : Prop :=
  ∀ V : Submodule ℂ (Fin n → ℂ),
    (∀ g x, x ∈ V → (ρ g).val.mulVec x ∈ V) →
      V = ⊥ ∨ V = ⊤
end Oai

variable {G : Type} [Group G] {n : ℕ}

/-- The extra condition is exactly positive rank. -/
theorem simple_iff (ρ : G →* Oai.GLC n) :
    Gln.Simple (fun g => (ρ g).val) ↔ 0 < n ∧ Oai.Irreducible ρ := Iff.rfl

/-- The same test for the other gln predicate, specialized to complex matrices. -/
theorem matrix_iff (ρ : G →* Oai.GLC n) :
    Gln.IsIrreducible ρ ↔ 0 < n ∧ Oai.Irreducible ρ := Iff.rfl

theorem positive_rank (ρ : G →* Oai.GLC n) (hn : n ≠ 0) :
    Gln.Simple (fun g => (ρ g).val) ↔ Oai.Irreducible ρ := by
  rw [simple_iff]
  exact and_iff_right (Nat.pos_of_ne_zero hn)

/-- This rank is excluded from the OpenAI conclusion. -/
theorem empty_rank (ρ : G →* Oai.GLC 0) :
    Oai.Irreducible ρ ∧ ¬ Gln.Simple (fun g => (ρ g).val) := by
  constructor
  · intro V _
    left
    apply le_antisymm _ bot_le
    intro x _
    rw [Submodule.mem_bot]
    funext i
    exact Fin.elim0 i
  · intro h
    exact (Nat.lt_irrefl 0) h.1

#print axioms simple_iff
#print axioms matrix_iff
#print axioms positive_rank
#print axioms empty_rank
end SameStatement
end
