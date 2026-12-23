import Erdos317Part2

namespace Erdos317Part2
open Finset

def L (n : ℕ) := (Icc 1 n).lcm id
def Hit (n : ℕ) (δ : ℕ → ℤ) : Prop :=
  (∀ k ∈ Icc 1 n, δ k = -1 ∨ δ k = 0 ∨ δ k = 1) ∧
  |∑ k ∈ Icc 1 n, (δ k : ℚ) / k| = 1 / (L n : ℚ)

private lemma dL {n k : ℕ} (h : k ∈ Icc 1 n) : k ∣ L n :=
  Finset.dvd_lcm (f := id) h

private lemma Lpos (n : ℕ) : 0 < L n := by
  apply Nat.pos_of_ne_zero
  apply Finset.lcm_ne_zero_iff.mpr
  intro k hk
  exact Nat.ne_of_gt (mem_Icc.mp hk).1

theorem clear_hit {n : ℕ} {δ : ℕ → ℤ} (h : Hit n δ) :
    (∑ k ∈ Icc 1 n, δ k * ((L n / k : ℕ) : ℤ)) = 1 ∨
    (∑ k ∈ Icc 1 n, δ k * ((L n / k : ℕ) : ℤ)) = -1 := by
  have hl : (0 : ℚ) < L n := by exact_mod_cast Lpos n
  have eq : ((∑ k ∈ Icc 1 n, δ k * ((L n / k : ℕ) : ℤ) : ℤ) : ℚ) =
      (∑ k ∈ Icc 1 n, (δ k : ℚ) / k) * L n := by
    rw [Int.cast_sum, sum_mul]
    refine sum_congr rfl ?_
    intro k hk
    have hk' : (0 : ℚ) < k := by exact_mod_cast (show 0 < k from (mem_Icc.mp hk).1)
    have aux : ((L n / k : ℕ) : ℚ) * k = L n := by exact_mod_cast Nat.div_mul_cancel (dL hk)
    rw [Int.cast_mul, Int.cast_natCast, ← aux, mul_comm _ (k : ℚ), ← mul_assoc,
      div_mul_cancel₀ _ hk'.ne']
  have a : |((∑ k ∈ Icc 1 n, δ k * ((L n / k : ℕ) : ℤ) : ℤ) : ℚ)| = 1 := by
    rw [eq, abs_mul, h.2, abs_of_pos hl, div_mul_cancel₀ _ hl.ne']
  rcases le_total 0 (∑ k ∈ Icc 1 n, δ k * ((L n / k : ℕ) : ℤ)) with u | u
  · rw [abs_of_nonneg (by exact_mod_cast u)] at a
    left
    exact_mod_cast a
  · rw [abs_of_nonpos (by exact_mod_cast u)] at a
    right
    have aux := congrArg Neg.neg a
    rw [neg_neg] at aux
    exact_mod_cast aux

private lemma other {n p k : ℕ} (hp : p.Prime) (hpn : p ≤ n)
    (hk : k ∈ Icc 1 n) (hnd : ¬ p ∣ k) : (p : ℤ) ∣ ((L n / k : ℕ) : ℤ) := by
  have aux : p ∣ k * (L n / k) := by
    rw [Nat.mul_div_cancel' (dL hk)]
    exact dL (mem_Icc.mpr ⟨hp.pos,hpn⟩)
  exact_mod_cast (hp.dvd_mul.mp aux).resolve_left hnd

theorem top_hit {n p : ℕ} {δ : ℕ → ℤ} (h : Hit n δ)
    (hp : p.Prime) (hpn : p ≤ n) (hn : n < 2*p) :
    (δ p = 1 ∨ δ p = -1) ∧ (((L n / p : ℕ) : ℤ)^2 ≡ 1 [ZMOD (p : ℤ)]) := by
  refine top_band_sq_mod_p hp (mem_Icc.mpr ⟨hp.pos,hpn⟩) h.1 ?_ (clear_hit h)
  intro k hk hne
  apply other hp hpn hk
  intro hd
  exact hne (Nat.eq_of_dvd_of_lt_two_mul (Nat.ne_of_gt (mem_Icc.mp hk).1) hd
    (lt_of_le_of_lt (mem_Icc.mp hk).2 hn))

theorem spacing_hit {n m : ℕ} {δ η : ℕ → ℤ} (h : Hit n δ) (g : Hit m η)
    (hn : n < m) (hd : L n ≠ L m) :
    (∏ p ∈ (Icc 1 n).filter (fun p => p.Prime ∧ m < 2*p), p) < (L m / L n)^2 := by
  have dvd : L n ∣ L m := by
    apply Finset.lcm_dvd
    intro k hk
    exact dL (mem_Icc.mpr ⟨(mem_Icc.mp hk).1, (mem_Icc.mp hk).2.trans hn.le⟩)
  have he := Nat.div_mul_cancel dvd
  have hm : 2 ≤ L m / L n := by
    have hm0 := Lpos m
    by_contra! hlt
    interval_cases L m / L n <;> simp at he <;> omega
  have hprod : (∏ p ∈ (Icc 1 n).filter (fun p => p.Prime ∧ m < 2*p), p) ∣
      (L m / L n)^2 - 1 := by
    refine prod_primes_dvd (fun p hp => (mem_filter.mp hp).2.1) ?_
    intro p hp
    obtain ⟨hk, hp', hmp⟩ := mem_filter.mp hp
    have hpn := (mem_Icc.mp hk).2
    refine plateau_ratio_dvd_sq_sub_one (top_hit h hp' hpn (hn.trans hmp)).2
      (top_hit g hp' (hpn.trans hn.le) hmp).2 ?_ (by omega : 1 ≤ L m / L n)
    rw [← Nat.mul_div_assoc _ (dL hk), he]
  have hpos : 0 < (L m / L n)^2 - 1 := by
    have : 4 ≤ (L m / L n)^2 := by nlinarith
    omega
  exact lt_of_le_of_lt (Nat.le_of_dvd hpos hprod) (by omega)

theorem second_hit {n p : ℕ} {δ : ℕ → ℤ} (h : Hit n δ)
    [hp : Fact p.Prime] (h24 : p % 24 = 1) (hlo : 2*p ≤ n) (hhi : n < 3*p) :
    legendreSym p ((L n / p : ℕ) : ℤ) = 1 := by
  have pp := hp.out.pos
  have h1 : p ∈ Icc 1 n := mem_Icc.mpr (by omega)
  have h2 : 2*p ∈ Icc 1 n := mem_Icc.mpr (by omega)
  have h2' : 2*p ∈ (Icc 1 n).erase p := mem_erase.mpr ⟨by omega,h2⟩
  let w := fun k : ℕ => δ k * ((L n / k : ℕ) : ℤ)
  let s := ((Icc 1 n).erase p).erase (2*p)
  have hd : (p : ℤ) ∣ ∑ k ∈ s, w k := by
    apply Finset.dvd_sum
    intro k hk
    obtain ⟨ne2,hk'⟩ := mem_erase.mp hk
    obtain ⟨ne1,hk''⟩ := mem_erase.mp hk'
    apply dvd_mul_of_dvd_right
    apply other hp.out (by omega) hk''
    rintro ⟨j,hj⟩
    obtain ⟨hk0,hkn⟩ := mem_Icc.mp hk''
    have hj3 : j < 3 := by
      by_contra! hle
      have := Nat.mul_le_mul_left p hle
      omega
    interval_cases j <;> omega
  have rel : 2 * (L n / (2*p)) = L n / p := by
    apply Nat.eq_of_mul_eq_mul_right pp
    rw [mul_right_comm, mul_comm 2 p, mul_comm (p*2), mul_comm p 2,
        Nat.div_mul_cancel (dL h2), Nat.div_mul_cancel (dL h1)]
  have rel' : (2 : ℤ) * ↑(L n / (2*p)) = ↑(L n / p) := by exact_mod_cast rel
  let c := 2 * δ p + δ (2*p)
  let a : ℤ := ↑(L n / p)
  have eq : 2 * ∑ k ∈ Icc 1 n, w k = c * a + 2 * ∑ k ∈ s, w k := by
    rw [← add_sum_erase _ w h1, ← add_sum_erase _ w h2']
    change 2 * (δ p * a + (δ (2*p) * ↑(L n / (2*p)) + _)) = _
    unfold c a
    linear_combination δ (2*p) * rel'
  have cong : c * a ≡ 2 [ZMOD (p : ℤ)] ∨ c * a ≡ -2 [ZMOD (p : ℤ)] := by
    have hs : (∑ k ∈ Icc 1 n, w k) = 1 ∨ (∑ k ∈ Icc 1 n, w k) = -1 := clear_hit h
    rcases hs with u | u
    · left
      rw [Int.modEq_iff_dvd, show 2 - c*a = 2 * ∑ k ∈ s, w k by rw [u] at eq; linarith]
      exact dvd_mul_of_dvd_right hd _
    · right
      rw [Int.modEq_iff_dvd, show -2 - c*a = 2 * ∑ k ∈ s, w k by rw [u] at eq; linarith]
      exact dvd_mul_of_dvd_right hd _
  have hc : c ≠ 0 := by
    intro hz
    have hh : (p : ℤ) ∣ 2 := by
      simp [hz, Int.modEq_iff_dvd] at cong
      exact cong
    have := Int.le_of_dvd (by decide : (0 : ℤ) < 2) hh
    have := hp.out.one_lt
    omega
  apply k2_mod24_legendre_eq_one h24 _ cong
  have := h.1 p h1
  have := h.1 (2*p) h2
  dsimp [c] at *
  omega

end Erdos317Part2
