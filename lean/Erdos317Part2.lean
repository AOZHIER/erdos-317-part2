import Mathlib.Data.Int.ModEq
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
import Mathlib.Tactic

/-!
# Erdős–Graham Problem #317 (Part 2): Core Formalized Obstructions

Machine-checked Lean 4.36.0 proofs of the algebraic and quadratic-reciprocity
core behind the unconditional LCM-plateau sparsity theorem (`5.49 log X`) and
quadratic-reciprocity obstructions (`p ≡ 1 mod 4` and `k=2, p ≡ 1 mod 24`) for
Erdős–Graham Problem #317 Part 2:

  `|∑_{k=1}^n δ_k / k| > 1 / lcm(1, ..., n)` for `δ_k ∈ {-1, 0, 1}` (nonzero sum).

Author: Ao Yuan.
Zero `sorry`, zero custom axioms.
-/

namespace Erdos317Part2

open Finset

/-- Core Lemma 1 (Top-Band Congruence):
If a signed reciprocal sum with `δ_k ∈ {-1, 0, 1}` attains `±1 / L` (written in
cleared-denominator integer form `∑_{k=1}^n δ_k * (L / k) = ±1`), and prime `p`
divides `L / k` for every `k ≠ p` in `1..n`, then `δ_p ∈ {-1, 1}` and
`(L / p)^2 ≡ 1 (mod p)`. -/
theorem top_band_sq_mod_p
    {n L p : ℕ} {δ : ℕ → ℤ}
    (hp : p.Prime)
    (hp_mem : p ∈ Icc 1 n)
    (hδ : ∀ k ∈ Icc 1 n, δ k = -1 ∨ δ k = 0 ∨ δ k = 1)
    (hdiv_other : ∀ k ∈ Icc 1 n, k ≠ p → (p : ℤ) ∣ ((L / k : ℕ) : ℤ))
    (hsum : (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = 1 ∨
            (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = -1) :
    (δ p = 1 ∨ δ p = -1) ∧ (((L / p : ℕ) : ℤ) ^ 2 ≡ 1 [ZMOD (p : ℤ)]) := by
  have hsum_split :
      ∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ) =
        δ p * ((L / p : ℕ) : ℤ) + ∑ k ∈ (Icc 1 n).erase p, δ k * ((L / k : ℕ) : ℤ) := by
    rw [← Finset.add_sum_erase _ _ hp_mem]
  have hdiv_rest : (p : ℤ) ∣ ∑ k ∈ (Icc 1 n).erase p, δ k * ((L / k : ℕ) : ℤ) := by
    apply Finset.dvd_sum
    intro k hk
    have hk_ne : k ≠ p := (Finset.mem_erase.mp hk).1
    have hk_mem : k ∈ Icc 1 n := (Finset.mem_erase.mp hk).2
    exact dvd_mul_of_dvd_right (hdiv_other k hk_mem hk_ne) (δ k)
  have hcong : δ p * ((L / p : ℕ) : ℤ) ≡ 1 [ZMOD (p : ℤ)] ∨
               δ p * ((L / p : ℕ) : ℤ) ≡ -1 [ZMOD (p : ℤ)] := by
    rcases hsum with h1 | hm1
    · left
      rw [Int.modEq_iff_dvd]
      have : (1 : ℤ) - δ p * ((L / p : ℕ) : ℤ) =
          ∑ k ∈ (Icc 1 n).erase p, δ k * ((L / k : ℕ) : ℤ) := by linarith
      rw [this]
      exact hdiv_rest
    · right
      rw [Int.modEq_iff_dvd]
      have : (-1 : ℤ) - δ p * ((L / p : ℕ) : ℤ) =
          ∑ k ∈ (Icc 1 n).erase p, δ k * ((L / k : ℕ) : ℤ) := by linarith
      rw [this]
      exact hdiv_rest
  have hp_gt1 : (1 : ℤ) < (p : ℤ) := by exact_mod_cast hp.one_lt
  have hδp_ne0 : δ p ≠ 0 := by
    intro h0
    rcases hcong with hc | hc
    · rw [h0, zero_mul, Int.modEq_iff_dvd, sub_zero] at hc
      have hle : (p : ℤ) ≤ 1 := Int.le_of_dvd zero_lt_one hc
      linarith
    · rw [h0, zero_mul, Int.modEq_iff_dvd, sub_zero] at hc
      have hc' : (p : ℤ) ∣ (1 : ℤ) := by
        simpa using dvd_neg.mp hc
      have hle : (p : ℤ) ≤ 1 := Int.le_of_dvd zero_lt_one hc'
      linarith
  have hδp_pm : δ p = 1 ∨ δ p = -1 := by
    rcases hδ p hp_mem with h | h | h
    · right; exact h
    · exact absurd h hδp_ne0
    · left; exact h
  refine ⟨hδp_pm, ?_⟩
  have hsq : (δ p * ((L / p : ℕ) : ℤ)) ^ 2 ≡ 1 [ZMOD (p : ℤ)] := by
    rcases hcong with hc | hc
    · simpa using hc.pow 2
    · simpa using hc.pow 2
  have hδp_sq : (δ p) ^ 2 = 1 := by
    rcases hδp_pm with h | h <;> simp [h]
  rw [mul_pow, hδp_sq, one_mul] at hsq
  exact hsq

/-- Contrapositive interface: a failed top-band square congruence rules out an exact
`±1` cleared-denominator sum. -/
theorem no_unit_sum_of_top_band_failure
    {n L p : ℕ} {δ : ℕ → ℤ}
    (hp : p.Prime)
    (hp_mem : p ∈ Icc 1 n)
    (hδ : ∀ k ∈ Icc 1 n, δ k = -1 ∨ δ k = 0 ∨ δ k = 1)
    (hdiv_other : ∀ k ∈ Icc 1 n, k ≠ p → (p : ℤ) ∣ ((L / k : ℕ) : ℤ))
    (hnot : ¬ (((L / p : ℕ) : ℤ) ^ 2 ≡ 1 [ZMOD (p : ℤ)])) :
    ¬ ((∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = 1 ∨
       (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = -1) := by
  intro hsum
  exact hnot (top_band_sq_mod_p hp hp_mem hδ hdiv_other hsum).2

/-- Core Lemma 2 (Plateau Ratio Square Congruence):
If a shared prime `p` satisfies `(L1/p)^2 ≡ 1 (mod p)` and `(L2/p)^2 ≡ 1 (mod p)`
with `L2 / p = M * (L1 / p)` and `M ≥ 1`, then `p ∣ (M^2 - 1)`. -/
theorem plateau_ratio_dvd_sq_sub_one
    {p a1 a2 M : ℕ}
    (h1 : ((a1 : ℤ) ^ 2) ≡ 1 [ZMOD (p : ℤ)])
    (h2 : ((a2 : ℤ) ^ 2) ≡ 1 [ZMOD (p : ℤ)])
    (hratio : a2 = M * a1)
    (hM : 1 ≤ M) :
    p ∣ (M ^ 2 - 1) := by
  have h2' : ((M : ℤ) ^ 2 * (a1 : ℤ) ^ 2) ≡ 1 [ZMOD (p : ℤ)] := by
    rw [hratio] at h2
    push_cast at h2
    simpa [mul_pow] using h2
  have hmul : ((M : ℤ) ^ 2 * (a1 : ℤ) ^ 2) ≡ ((M : ℤ) ^ 2 * 1) [ZMOD (p : ℤ)] :=
    h1.mul_left ((M : ℤ) ^ 2)
  have hM2 : ((M : ℤ) ^ 2) ≡ 1 [ZMOD (p : ℤ)] := by
    simpa using hmul.symm.trans h2'
  have hdvd_int : (p : ℤ) ∣ ((M : ℤ) ^ 2 - 1) := by
    exact (Int.modEq_iff_dvd.mp hM2.symm)
  have hM2_ge1 : 1 ≤ M ^ 2 := by nlinarith
  have hdvd_nat : (p : ℤ) ∣ ((M ^ 2 - 1 : ℕ) : ℤ) := by
    simpa [Nat.cast_sub hM2_ge1] using hdvd_int
  exact Int.ofNat_dvd.mp hdvd_nat

/-- Core Lemma 3 (Product of Distinct Primes Divisibility):
If every prime `p ∈ S` divides `K`, then `∏ p ∈ S, p` divides `K`. -/
theorem prod_primes_dvd
    {S : Finset ℕ} {K : ℕ}
    (hprime : ∀ p ∈ S, p.Prime)
    (hdvd : ∀ p ∈ S, p ∣ K) :
    (∏ p ∈ S, p) ∣ K := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [Finset.prod_insert ha]
    have ha_prime : a.Prime := hprime a (Finset.mem_insert_self a s)
    have ha_dvd : a ∣ K := hdvd a (Finset.mem_insert_self a s)
    have hs_dvd : (∏ p ∈ s, p) ∣ K :=
      ih (fun p hp => hprime p (Finset.mem_insert_of_mem hp))
         (fun p hp => hdvd p (Finset.mem_insert_of_mem hp))
    have hcop : Nat.Coprime a (∏ p ∈ s, p) := by
      apply Nat.Coprime.prod_right
      intro p hp
      have hp_prime : p.Prime := hprime p (Finset.mem_insert_of_mem hp)
      have hne : a ≠ p := fun h => ha (h ▸ hp)
      exact (Nat.coprime_primes ha_prime hp_prime).mpr hne
    exact hcop.mul_dvd_of_dvd_of_dvd ha_dvd hs_dvd

/-- Core Lemma 4 (Theorem 1 Spacing Contradiction):
Whenever `M ≥ 2` (distinct LCM plateaus) and `M^2 - 1 < P`, `P ∣ (M^2 - 1)` is impossible. -/
theorem plateau_spacing_contradiction
    {M P : ℕ}
    (hM : 2 ≤ M)
    (hsize : M ^ 2 - 1 < P)
    (hdvd : P ∣ (M ^ 2 - 1)) :
    False := by
  have hpos : 0 < M ^ 2 - 1 := by
    have : 4 ≤ M ^ 2 := by nlinarith
    omega
  have hle : P ≤ M ^ 2 - 1 := Nat.le_of_dvd hpos hdvd
  omega

private lemma legendreSym_eq_of_modEq {p : ℕ} [Fact p.Prime] {a b : ℤ}
    (h : a ≡ b [ZMOD (p : ℤ)]) : legendreSym p a = legendreSym p b := by
  have hz : (a : ZMod p) = (b : ZMod p) := (ZMod.intCast_eq_intCast_iff a b p).mpr h
  simp [legendreSym, hz]

/-- Core Lemma 5 (Theorem 2 Top-Band QR Obstruction, `p ≡ 1 mod 4`):
If prime `p ≡ 1 (mod 4)` and `a^2 ≡ 1 (mod p)`, then `legendreSym p a = 1`. -/
theorem qr1_legendre_eq_one
    {p : ℕ} {a : ℤ}
    [Fact p.Prime]
    (hp4 : p % 4 = 1)
    (hsq : a ^ 2 ≡ 1 [ZMOD (p : ℤ)]) :
    legendreSym p a = 1 := by
  have hz : ((a : ZMod p) ^ 2) = 1 := by
    have := (ZMod.intCast_eq_intCast_iff (a ^ 2) 1 p).mpr hsq
    simpa using this
  have hpm : (a : ZMod p) = 1 ∨ (a : ZMod p) = -1 := sq_eq_one_iff.mp hz
  have hmod : p ≠ 2 := by omega
  rcases hpm with h1 | hm1
  · have hcong : a ≡ 1 [ZMOD (p : ℤ)] := (ZMod.intCast_eq_intCast_iff a 1 p).mp (by simpa using h1)
    rw [legendreSym_eq_of_modEq hcong]
    simp
  · have hcong : a ≡ -1 [ZMOD (p : ℤ)] := (ZMod.intCast_eq_intCast_iff a (-1) p).mp (by simpa using hm1)
    rw [legendreSym_eq_of_modEq hcong, legendreSym.at_neg_one hmod]
    simp [ZMod.χ₄_nat_one_mod_four hp4]

/-- Core Lemma 6 (Theorem 2 `k = 2` Layer Mod-24 QR Obstruction):
If prime `p ≡ 1 (mod 24)`, `c ∈ {-3, -2, -1, 1, 2, 3}`, and `c * a ≡ ±2 (mod p)`,
then `legendreSym p a = 1`. -/
theorem k2_mod24_legendre_eq_one
    {p : ℕ} {c a : ℤ}
    [Fact p.Prime]
    (hp24 : p % 24 = 1)
    (hc : c = -3 ∨ c = -2 ∨ c = -1 ∨ c = 1 ∨ c = 2 ∨ c = 3)
    (hcong : c * a ≡ 2 [ZMOD (p : ℤ)] ∨ c * a ≡ -2 [ZMOD (p : ℤ)]) :
    legendreSym p a = 1 := by
  have hp_ne2 : p ≠ 2 := by omega
  have hp4 : p % 4 = 1 := by omega
  have hp8 : p % 8 = 1 := by omega
  have hneg1 : legendreSym p (-1) = 1 := by
    rw [legendreSym.at_neg_one hp_ne2]
    simp [ZMod.χ₄_nat_one_mod_four hp4]
  have h2 : legendreSym p 2 = 1 := by
    have hp8z : (p : ZMod 8) = 1 := by
      have hdiv : p = 8 * (p / 8) + 1 := by omega
      have h8 : (8 : ZMod 8) = 0 := by decide
      calc
        (p : ZMod 8) = ((8 * (p / 8) + 1 : ℕ) : ZMod 8) := by rw [← hdiv]
        _ = (8 : ZMod 8) * ((p / 8 : ℕ) : ZMod 8) + 1 := by push_cast; rfl
        _ = 1 := by rw [h8, zero_mul, zero_add]
    rw [legendreSym.at_two hp_ne2, hp8z]
    decide
  have h3 : legendreSym p 3 = 1 := by
    have hqr := legendreSym.quadratic_reciprocity' hp_ne2 (by decide : (3 : ℕ) ≠ 2)
    have h3p : legendreSym 3 (p : ℤ) = 1 := by
      have hp3z : (p : ℤ) ≡ 1 [ZMOD (3 : ℤ)] := by
        rw [Int.ModEq]; omega
      rw [legendreSym_eq_of_modEq hp3z]
      simp
    have hpow : (-1 : ℤ) ^ (p / 2) = 1 := by
      have heven : Even (p / 2) := ⟨p / 4, by omega⟩
      exact heven.neg_one_pow
    have hqr' : legendreSym 3 (p : ℤ) = legendreSym p 3 := by
      simpa [hpow] using hqr
    rw [← hqr', h3p]
  have hca : legendreSym p (c * a) = 1 := by
    rcases hcong with hpos | hneg
    · rw [legendreSym_eq_of_modEq hpos, h2]
    · rw [legendreSym_eq_of_modEq hneg]
      have : (-2 : ℤ) = (-1) * 2 := by norm_num
      rw [this, legendreSym.mul, hneg1, h2, mul_one]
  have hc_leg : legendreSym p c = 1 := by
    rcases hc with rfl | rfl | rfl | rfl | rfl | rfl
    · have : (-3 : ℤ) = (-1) * 3 := by norm_num
      rw [this, legendreSym.mul, hneg1, h3, mul_one]
    · have : (-2 : ℤ) = (-1) * 2 := by norm_num
      rw [this, legendreSym.mul, hneg1, h2, mul_one]
    · exact hneg1
    · simp
    · exact h2
    · exact h3
  rw [legendreSym.mul, hc_leg, one_mul] at hca
  exact hca




/-- Exposed top-band sign interface.  If the top-band residue is a chosen sign
`ε ∈ {1,-1}`, then an exact target `t ∈ {1,-1}` forces
`δ p * ε = t`.  This makes the sign bookkeeping available to later CRT
arguments without asserting any asymptotic statement. -/
theorem top_band_sign_of_residue
    {n L p : ℕ} {δ : ℕ → ℤ} {t ε : ℤ}
    (hp : p.Prime)
    (hp_ne2 : p ≠ 2)
    (hp_mem : p ∈ Icc 1 n)
    (hδ : ∀ k ∈ Icc 1 n, δ k = -1 ∨ δ k = 0 ∨ δ k = 1)
    (hdiv_other : ∀ k ∈ Icc 1 n, k ≠ p →
      (p : ℤ) ∣ ((L / k : ℕ) : ℤ))
    (ht : t = 1 ∨ t = -1)
    (hε : ε = 1 ∨ ε = -1)
    (hres : ((L / p : ℕ) : ℤ) ≡ ε [ZMOD (p : ℤ)])
    (hsum : (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = t) :
    δ p * ε = t := by
  have hsum_split :
      ∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ) =
        δ p * ((L / p : ℕ) : ℤ) +
          ∑ k ∈ (Icc 1 n).erase p, δ k * ((L / k : ℕ) : ℤ) := by
    rw [← Finset.add_sum_erase _ _ hp_mem]
  have hdiv_rest : (p : ℤ) ∣
      ∑ k ∈ (Icc 1 n).erase p, δ k * ((L / k : ℕ) : ℤ) := by
    apply Finset.dvd_sum
    intro k hk
    have hk_ne : k ≠ p := (Finset.mem_erase.mp hk).1
    have hk_mem : k ∈ Icc 1 n := (Finset.mem_erase.mp hk).2
    exact dvd_mul_of_dvd_right (hdiv_other k hk_mem hk_ne) (δ k)
  have hcong : δ p * ((L / p : ℕ) : ℤ) ≡ t [ZMOD (p : ℤ)] := by
    rw [Int.modEq_iff_dvd]
    have hdiff : t - δ p * ((L / p : ℕ) : ℤ) =
        ∑ k ∈ (Icc 1 n).erase p, δ k * ((L / k : ℕ) : ℤ) := by
      rw [hsum_split] at hsum
      linarith
    rw [hdiff]
    exact hdiv_rest
  have hmul : δ p * ((L / p : ℕ) : ℤ) ≡ δ p * ε [ZMOD (p : ℤ)] :=
    hres.mul_left (δ p)
  have hsign : δ p * ε ≡ t [ZMOD (p : ℤ)] := hmul.symm.trans hcong
  have hsum_pm :
      (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = 1 ∨
        (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = -1 := by
    rcases ht with ht1 | htm1
    · exact Or.inl (hsum.trans ht1)
    · exact Or.inr (hsum.trans htm1)
  have hδpm : δ p = 1 ∨ δ p = -1 :=
    (top_band_sq_mod_p hp hp_mem hδ hdiv_other hsum_pm).1
  have sign_of_modEq : ∀ d e u : ℤ,
      (d = 1 ∨ d = -1) → (e = 1 ∨ e = -1) → (u = 1 ∨ u = -1) →
      d * e ≡ u [ZMOD (p : ℤ)] → d * e = u := by
    intro d e u hd he hu hmod
    rcases hd with rfl | rfl <;> rcases he with rfl | rfl <;>
      rcases hu with rfl | rfl
    all_goals try { rfl }
    all_goals
      have hdvd : (p : ℤ) ∣ (2 : ℤ) := by
        have h := Int.modEq_iff_dvd.mp hmod
        norm_num at h ⊢
        exact h
      have hp_gt1 : (1 : ℤ) < (p : ℤ) := by exact_mod_cast hp.one_lt
      have hle : (p : ℤ) ≤ 2 := Int.le_of_dvd (by norm_num) hdvd
      omega
  exact sign_of_modEq (δ p) ε t hδpm hε ht hsign


/-- If both `p` and `2*p` divide a positive integer `L`, exact division gives
`L/p = 2*(L/(2*p))`.  This isolates the elementary quotient identity used by
second-band arguments. -/
theorem quotient_two_mul_of_dvd
    {L p : ℕ} (hp : 0 < p) (hpd : p ∣ L) (h2pd : 2 * p ∣ L) :
    L / p = 2 * (L / (2 * p)) := by
  rcases hpd with ⟨a, ha⟩
  rcases h2pd with ⟨b, hb⟩
  have hab : a = 2 * b := by
    apply Nat.eq_of_mul_eq_mul_left hp
    calc
      p * a = L := ha.symm
      _ = 2 * p * b := hb
      _ = p * (2 * b) := by ring
  have hLp : L / p = a := by
    apply Nat.div_eq_of_eq_mul_right hp
    exact ha
  have hL2p : L / (2 * p) = b := by
    apply Nat.div_eq_of_eq_mul_right
    · exact Nat.mul_pos (by norm_num) hp
    · exact hb
  rw [hLp, hL2p, hab]


/-- Specialization of `quotient_two_mul_of_dvd` to the LCM of `1,...,n`.
The single membership assumption `2*p ∈ Icc 1 n` supplies both divisibilities. -/
theorem lcm_second_band_quotient_identity
    {n p : ℕ} (hp : 0 < p) (h2p_mem : 2 * p ∈ Icc 1 n) :
    (Icc 1 n).lcm id / p =
      2 * ((Icc 1 n).lcm id / (2 * p)) := by
  have hp_mem : p ∈ Icc 1 n := by
    rcases Finset.mem_Icc.mp h2p_mem with ⟨hlo, hhi⟩
    exact Finset.mem_Icc.mpr (by omega)
  have hp_dvd : p ∣ (Icc 1 n).lcm id := by
    simpa using (Finset.dvd_lcm (f := id) hp_mem)
  have h2p_dvd : 2 * p ∣ (Icc 1 n).lcm id := by
    simpa using (Finset.dvd_lcm (f := id) h2p_mem)
  exact quotient_two_mul_of_dvd hp hp_dvd h2p_dvd

/-- Second-band obstruction.  If `p` and `2p` are the only terms that may
fail to be divisible by `p`, and `L/p = 2*(L/(2p))`, then an exact `±1`
cleared-denominator sum forces the combined coefficient
`2*δ p + δ (2*p)` to be nonzero.  This is the purely algebraic part of the
second-band local test. -/
theorem second_band_coeff_ne_zero
    {n L p : ℕ} {δ : ℕ → ℤ}
    (hp : p.Prime)
    (hp_mem : p ∈ Icc 1 n)
    (h2p_mem : 2 * p ∈ Icc 1 n)
    (hdiv_other : ∀ k ∈ Icc 1 n, k ≠ p → k ≠ 2 * p →
      (p : ℤ) ∣ ((L / k : ℕ) : ℤ))
    (hquot : (L / p : ℕ) = 2 * (L / (2 * p) : ℕ))
    (hsum : (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = 1 ∨
            (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) = -1) :
    2 * δ p + δ (2 * p) ≠ 0 := by
  classical
  have hne : p ≠ 2 * p := by
    nlinarith [hp.one_lt]
  have h2p_mem_erase : 2 * p ∈ (Icc 1 n).erase p := by
    have hne' : 2 * p ≠ p := by nlinarith [hp.one_lt]
    exact Finset.mem_erase.mpr ⟨hne', h2p_mem⟩
  have hsum_split :
      (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) =
        δ p * ((L / p : ℕ) : ℤ) +
          (δ (2 * p) * ((L / (2 * p) : ℕ) : ℤ) +
            ∑ k ∈ (Icc 1 n).erase p |>.erase (2 * p),
              δ k * ((L / k : ℕ) : ℤ)) := by
    rw [← Finset.add_sum_erase _ _ hp_mem]
    congr 1
    rw [← Finset.add_sum_erase _ _ h2p_mem_erase]
  have hdiv_rest :
      (p : ℤ) ∣ ∑ k ∈ (Icc 1 n).erase p |>.erase (2 * p),
        δ k * ((L / k : ℕ) : ℤ) := by
    apply Finset.dvd_sum
    intro k hk
    have hk2 : k ∈ (Icc 1 n).erase p := Finset.mem_erase.mp hk |>.2
    have hk_ne2 : k ≠ 2 * p := Finset.mem_erase.mp hk |>.1
    have hk_nep : k ≠ p := (Finset.mem_erase.mp hk2).1
    have hk_mem : k ∈ Icc 1 n := (Finset.mem_erase.mp hk2).2
    exact dvd_mul_of_dvd_right (hdiv_other k hk_mem hk_nep hk_ne2) (δ k)
  intro hzero
  have hquotZ : ((L / p : ℕ) : ℤ) =
      2 * ((L / (2 * p) : ℕ) : ℤ) := by
    exact_mod_cast hquot
  have hpair_zero :
      δ p * ((L / p : ℕ) : ℤ) +
          δ (2 * p) * ((L / (2 * p) : ℕ) : ℤ) = 0 := by
    have hdelta : δ (2 * p) = -2 * δ p := by linarith
    rw [hquotZ, hdelta]
    ring
  have hdiv_total :
      (p : ℤ) ∣ (∑ k ∈ Icc 1 n, δ k * ((L / k : ℕ) : ℤ)) := by
    rw [hsum_split]
    have hpair_dvd : (p : ℤ) ∣
        δ p * ((L / p : ℕ) : ℤ) +
          δ (2 * p) * ((L / (2 * p) : ℕ) : ℤ) := by
      rw [hpair_zero]
      exact dvd_zero _
    have hdiv_combined : (p : ℤ) ∣
        (δ p * ((L / p : ℕ) : ℤ) +
          δ (2 * p) * ((L / (2 * p) : ℕ) : ℤ)) +
          ∑ k ∈ (Icc 1 n).erase p |>.erase (2 * p),
            δ k * ((L / k : ℕ) : ℤ) :=
      dvd_add hpair_dvd hdiv_rest
    simpa [add_assoc] using hdiv_combined
  rcases hsum with h1 | hm1
  · have hp_dvd_one : (p : ℤ) ∣ (1 : ℤ) := h1 ▸ hdiv_total
    have hp_gt1 : (1 : ℤ) < (p : ℤ) := by exact_mod_cast hp.one_lt
    have hle : (p : ℤ) ≤ 1 := Int.le_of_dvd zero_lt_one hp_dvd_one
    linarith
  · have hp_dvd_neg_one : (p : ℤ) ∣ (-1 : ℤ) := hm1 ▸ hdiv_total
    have hp_dvd_one : (p : ℤ) ∣ (1 : ℤ) := by simpa using dvd_neg.mp hp_dvd_neg_one
    have hp_gt1 : (1 : ℤ) < (p : ℤ) := by exact_mod_cast hp.one_lt
    have hle : (p : ℤ) ≤ 1 := Int.le_of_dvd zero_lt_one hp_dvd_one
    linarith

end Erdos317Part2
