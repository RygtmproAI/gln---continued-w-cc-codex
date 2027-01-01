import GaussianModel.Foundations.CodesAndCurves.Translation
import GaussianModel.Foundations.Sheaves.Reduction.Primes

/-!
# What observations determine a piece of a fixed World?

Clock translations hide the origin from pairwise distances.
Full reductions at one named prime, at unbounded depth, do distinguish pieces.
The finite-prefix test at the end also addresses existence.

Compile from the gln root after building the two imported modules.
-/

noncomputable section
set_option autoImplicit false
namespace Reconstruction
open GaussianFoundations Filter Topology

variable {L : Lin} [World L] {Z : Flow} {π : Primes Z}

section Clock

/-- Translate the input of the code. The prime divisors and the World stay fixed. -/
def shift (c : Code L π) (u : Z) : Code L π where
  toPrimeDivisors := c.toPrimeDivisors
  A z := c.A (u * z)
  bdl _ := c.bdl _
  uniformContinuous := Metric.uniformContinuous_iff.mpr fun ε h => by
    obtain ⟨δ, d, b⟩ := Metric.uniformContinuous_iff.mp c.uniformContinuous ε h
    exact ⟨δ, d, fun _ _ near => b (by simpa using near)⟩
  ht_le := by
    obtain ⟨C, hC⟩ := c.ht_le
    exact ⟨C * Z.exp u, fun z => by simpa only [Z.exp_mul, mul_assoc] using hC (u*z)⟩
  congruent := by
    intro ε e
    obtain ⟨h, h0, good⟩ := c.congruent ε e
    refine ⟨h * Z.exp u, mul_pos h0 (Z.exp_pos u), ?_⟩
    filter_upwards [good] with p hp z
    simpa only [Z.exp_mul, mul_assoc] using hp (u*z)
  exists_ne := by
    obtain ⟨x, y, h⟩ := c.exists_ne
    exact ⟨u⁻¹ * x, u⁻¹ * y, by simpa using h⟩

theorem shift_faithful (c : Code L π) (u : Z) (h : c.Faithful) : (shift c u).Faithful := by
  intro v zero fixed
  apply h v zero
  intro z
  simpa [shift, ← mul_assoc] using fixed (u⁻¹ * z)

theorem shift_lipschitz (c : Code L π) (u : Z) (h : c.Lipschitz) : (shift c u).Lipschitz := by
  obtain ⟨C, hC⟩ := h
  refine ⟨C / Z.exp u, fun a ha => ?_⟩
  filter_upwards [hC (a / Z.exp u) (div_pos ha (Z.exp_pos _))] with p hp z j hj
  have e : a / Z.exp u * Z.exp (u*z) = a * Z.exp z := by
    rw [Z.exp_mul, ← mul_assoc, div_mul_cancel₀ _ (Z.exp_pos _).ne']
  have q := hp (u*z) j hj
  rw [e, ← mul_div_assoc] at q
  change distAt ((a * Z.exp z * Z.pos (π.cls p)) • c.div p)
    (c.A (u * (z * π.cls p ^ j))) (c.A (u*z)) ≤ C / Z.exp u * a
  rw [← mul_assoc u, div_mul_eq_mul_div]
  exact q

/-- All ranks and all pairwise distances survive a common real time shift. -/
theorem same_geometry (c : Code L π) (r : ℝ) (z w : Z) :
    rk ((shift c (Z.real r)).A z) = rk (c.A z) ∧
    dist ((shift c (Z.real r)).A z) ((shift c (Z.real r)).A w) = dist (c.A z) (c.A w) := by
  refine ⟨c.rk_eq _ _, ?_⟩
  simpa only [shift, Z.real_comm] using c.dist_mul z w (Z.real r)

/-- A single labelled reading distinguishes any two real shifts of this code. -/
theorem anchor (c : Code L π) (z : Z) (r s : ℝ) :
    (shift c (Z.real r)).A z = (shift c (Z.real s)).A z ↔ r = s := by
  constructor
  · intro h
    have e := c.pos_eq (z := Z.real r * z) (z' := Z.real s * z) h
    simpa only [Z.pos_mul, Z.pos_real, add_left_inj] using e
  · rintro rfl
    rfl

end Clock

section Observations
variable [Reductions L] {P ι : Type} [Finite ι] (D : PrimeDivisors L P) (p : P)

/-- A structured observation at depth t. All candidates use the same target. -/
abbrev viewAt (t : ℝ) (X : L.Sub ι) := red (t • D.div p) X

/-- An explicit finite-depth error budget for bundles. -/
theorem budget {t : ℝ} (pos : 0 < t) {X Y : L.Sub ι} (b : Bdl X) (d : Bdl Y) :
    t * (dist X Y - dist (viewAt D p t X) (viewAt D p t Y)) ≤ 2 * ht X + 2 * ht Y := by
  have v := Reduction.posDiv_prime D p pos
  have a := distAt_liouville v.nonneg b d
  rwa [map_smul, D.divisorDegree_div, smul_eq_mul, mul_one, distAt_eq v] at a

/-- For two known bundles there is an explicit finite test. -/
theorem separate_pair {t H : ℝ} (pos : 0 < t) {X Y : L.Sub ι}
    (b : Bdl X) (d : Bdl Y) (bx : ht X ≤ H) (by' : ht Y ≤ H)
    (gap : 4 * H < t * dist X Y) : viewAt D p t X ≠ viewAt D p t Y := by
  intro same
  have h := budget D p pos (X := X) (Y := Y) b d
  rw [same, dist_self, sub_zero] at h
  linarith

/-- For arbitrary pieces, measured distances converge to the global metric.
The approximating bundles are chosen *before* choosing a sufficient depth. -/
theorem recover_distance (X Y : L.Sub ι) :
    Tendsto (fun t : ℝ => dist (viewAt D p t X) (viewAt D p t Y)) atTop (𝓝 (dist X Y)) := by
  refine Metric.tendsto_nhds.mpr fun ε e => ?_
  have eps : 0 < ε / 8 := by positivity
  obtain ⟨U, b, u⟩ := Metric.mem_closure_iff.mp (Degrees.dense X) _ eps
  obtain ⟨V, d, v⟩ := Metric.mem_closure_iff.mp (Degrees.dense Y) _ eps
  filter_upwards [eventually_gt_atTop (0 : ℝ),
    eventually_gt_atTop ((2 * ht U + 2 * ht V) / (ε / 2))] with t ht' big
  have h := budget D p ht' (X := U) (Y := V) b d
  have r := (div_lt_iff₀ (half_pos e)).mp big
  have s := lt_of_mul_lt_mul_left (h.trans_lt r) ht'.le
  have l := (dist_dist_dist_le X Y U V)
  have m := (dist_dist_dist_le (viewAt D p t X) (viewAt D p t Y)
    (viewAt D p t U) (viewAt D p t V)).trans
    (add_le_add ((red (t • D.div p)).dist_le X U) ((red (t • D.div p)).dist_le Y V))
  change dist (dist (viewAt D p t X) (viewAt D p t Y)) (dist X Y) < ε
  rw [Real.dist_eq, abs_lt]
  have nonexp : dist (viewAt D p t X) (viewAt D p t Y) ≤ dist X Y :=
    (red (t • D.div p)).dist_le X Y
  rw [Real.dist_eq, abs_le] at l m
  constructor <;> linarith

/-- Any unbounded sequence of depths tending to infinity suffices. -/
theorem distinguish {t : ℕ → ℝ} (deep : Tendsto t atTop atTop) {X Y : L.Sub ι}
    (same : ∀ n, viewAt D p (t n) X = viewAt D p (t n) Y) : X = Y := by
  have zero : Tendsto (fun n => dist (viewAt D p (t n) X) (viewAt D p (t n) Y)) atTop (𝓝 0) := by
    simp only [same, dist_self]
    exact tendsto_const_nhds
  exact dist_eq_zero.mp (tendsto_nhds_unique ((recover_distance D p X Y).comp deep) zero)

/-- A single clock label observed at one prime at depths tending to infinity
distinguishes every real shift of the same code. -/
theorem anchor_from_views (c : Code L π) (z : Z) (r s : ℝ)
    {t : ℕ → ℝ} (deep : Tendsto t atTop atTop) :
    (∀ n, viewAt D p (t n) ((shift c (Z.real r)).A z) =
      viewAt D p (t n) ((shift c (Z.real s)).A z)) ↔ r = s := by
  constructor
  · intro h
    exact (anchor c z r s).mp (distinguish D p deep h)
  · rintro rfl n
    rfl

/-- Dense labelled clock readings suffice by continuity. The divisor is shared. -/
theorem recover_code (c c' : Code L π) {S : Set Z} (dense : Dense S)
    {t : ℕ → ℝ} (deep : Tendsto t atTop atTop)
    (same : ∀ z ∈ S, ∀ n, viewAt D p (t n) (c.A z) = viewAt D p (t n) (c'.A z)) :
    c.A = c'.A :=
  funext (dense.induction (P := fun z => c.A z = c'.A z)
    (fun z hz => distinguish D p deep (same z hz))
    (isClosed_eq c.uniformContinuous.continuous c'.uniformContinuous.continuous))

/-- A list of measurements is realized by a unique bundle of height at most H
exactly when each finite prefix can be matched under that *same* height bound.
The witnesses for different prefixes need not initially be compatible. -/
theorem finite_prefix_iff {t : ℕ → ℝ} (pos : ∀ n, 0 < t n) (deep : Tendsto t atTop atTop)
    (H : ℝ) (data : ∀ n, (Red (t n • D.div p)).Sub ι) :
    (∃! X : L.Sub ι, (Bdl X ∧ ht X ≤ H) ∧ ∀ n, viewAt D p (t n) X = data n) ↔
    ∀ N : ℕ, ∃ X : L.Sub ι, (Bdl X ∧ ht X ≤ H) ∧
      ∀ n ≤ N, viewAt D p (t n) X = data n := by
  constructor
  · rintro ⟨X, ⟨b, h⟩, _⟩ N
    exact ⟨X, b, fun n _ => h n⟩
  intro finiteFits
  choose X bound fits using finiteFits
  have cs : CauchySeq X := by
    refine Metric.cauchySeq_iff.mpr fun ε e => ?_
    obtain ⟨k, big⟩ := (deep.eventually (eventually_gt_atTop (4 * H / ε))).exists
    refine ⟨k, fun i hi j hj => ?_⟩
    have h := budget D p (pos k) (X := X i) (Y := X j) (bound i).1 (bound j).1
    rw [fits i k hi, fits j k hj, dist_self, sub_zero] at h
    refine lt_of_mul_lt_mul_left ?_ (pos k).le
    linarith [(bound i).2, (bound j).2, (div_lt_iff₀ e).mp big]
  obtain ⟨Y, lim⟩ := cauchySeq_tendsto_of_complete cs
  have result (n : ℕ) : viewAt D p (t n) Y = data n := by
    have cont : Continuous (fun x : L.Sub ι => viewAt D p (t n) x) :=
      (LipschitzWith.mk_one fun x y => (red (t n • D.div p)).dist_le x y).continuous
    have lim' : Tendsto (fun j => viewAt D p (t n) (X j)) atTop (𝓝 (data n)) := by
      apply tendsto_const_nhds.congr'
      filter_upwards [eventually_ge_atTop n] with j hj using (fits j n hj).symm
    exact tendsto_nhds_unique ((cont.tendsto Y).comp lim) lim'
  have closed : Bdl Y ∧ ht Y ≤ H :=
    (Degrees.closed H).mem_of_tendsto lim (.of_forall bound)
  exact ⟨Y, ⟨closed, result⟩, fun W hw =>
    distinguish D p deep fun n => (hw.2 n).trans (result n).symm⟩

end Observations
end Reconstruction

#print axioms Reconstruction.shift_faithful
#print axioms Reconstruction.shift_lipschitz
#print axioms Reconstruction.same_geometry
#print axioms Reconstruction.anchor
#print axioms Reconstruction.budget
#print axioms Reconstruction.separate_pair
#print axioms Reconstruction.recover_distance
#print axioms Reconstruction.distinguish
#print axioms Reconstruction.anchor_from_views
#print axioms Reconstruction.recover_code
#print axioms Reconstruction.finite_prefix_iff
