import Erdos317Part2

open Finset
namespace Erdos317Part2

/-- Concrete LCM specialization of the top-band failure interface.  For a prime
`p` in `(n/2,n]`, every other denominator is coprime to `p`, so the abstract
local obstruction applies with `L = lcm(1,...,n)`. -/
theorem lcm_top_band_failure_no_unit_sum
    {n p : ℕ} (hp : p.Prime) (hp_le : p ≤ n) (hn_two : n < 2 * p)
    (hnot : ¬ (((Icc 1 n).lcm id / p : ℕ) : ℤ) ^ 2 ≡ 1 [ZMOD (p : ℤ)])
    {δ : ℕ → ℤ}
    (hδ : ∀ k ∈ Icc 1 n, δ k = -1 ∨ δ k = 0 ∨ δ k = 1) :
    ¬ ((∑ k ∈ Icc 1 n,
          δ k * (((Icc 1 n).lcm id / k : ℕ) : ℤ)) = 1 ∨
       (∑ k ∈ Icc 1 n,
          δ k * (((Icc 1 n).lcm id / k : ℕ) : ℤ)) = -1) := by
  apply no_unit_sum_of_top_band_failure hp
    (Finset.mem_Icc.mpr ⟨hp.one_le, hp_le⟩) hδ _ hnot
  intro k hk hkp
  have hk_dvd : k ∣ (Icc 1 n).lcm id := by
    exact Finset.dvd_lcm (f := id) hk
  have hp_dvd : p ∣ (Icc 1 n).lcm id := by
    exact Finset.dvd_lcm (f := id)
      (Finset.mem_Icc.mpr ⟨hp.one_le, hp_le⟩)
  have hp_not_dvd_k : ¬ p ∣ k := by
    intro hpk
    rcases hpk with ⟨a, ha⟩
    have hk_bounds := Finset.mem_Icc.mp hk
    have ha_cases : a = 0 ∨ a = 1 ∨ 2 ≤ a := by omega
    rcases ha_cases with rfl | rfl | ha
    · omega
    · exact hkp (by omega)
    · have hlarge : 2 * p ≤ k := by
        nlinarith
      omega
  have hcop : p.Coprime k := (hp.coprime_iff_not_dvd).mpr hp_not_dvd_k
  have hprod : p ∣ k * ((Icc 1 n).lcm id / k) := by
    rw [Nat.mul_div_cancel' hk_dvd]
    exact hp_dvd
  have hquot : p ∣ (Icc 1 n).lcm id / k :=
    hcop.dvd_of_dvd_mul_left hprod
  exact_mod_cast hquot

end Erdos317Part2
