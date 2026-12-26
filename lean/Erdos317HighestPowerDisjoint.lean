import Mathlib.Tactic

namespace Erdos317Part2

/-!
A reusable arithmetic core for highest-prime-power groups.
If two coprime moduli both exceed `sqrt n`, and the multiplier on the
second group is below `sqrt n`, their positive multiples cannot coincide.
For `Q_p = p^(v_p(L_n))`, one has `Q_p > sqrt n` and
`floor (n / Q_q) < sqrt n`, so this lemma supplies the disjointness
step used in the local-group analysis.
-/

/-- Positive multiples of two coprime moduli cannot meet under the
`sqrt n` bounds arising from highest prime powers. -/
theorem no_equal_scaled_coprime_above_sqrt
    {n Qp Qq mq j k : ℕ}
    (hQp : Nat.sqrt n < Qp)
    (hmq : mq < Nat.sqrt n)
    (hcop : Nat.Coprime Qp Qq)
    (hk : 1 ≤ k)
    (hkm : k ≤ mq)
    (heq : j * Qp = k * Qq) : False := by
  have hdiv : Qp ∣ k * Qq := by
    rw [← heq]
    exact dvd_mul_left Qp j
  have hdiv' : Qp ∣ Qq * k := by
    simpa [Nat.mul_comm] using hdiv
  have hkdiv : Qp ∣ k := hcop.dvd_of_dvd_mul_left hdiv'
  have hkle : k < Qp := lt_trans (lt_of_le_of_lt hkm hmq) hQp
  have hkzero : k = 0 := Nat.eq_zero_of_dvd_of_lt hkdiv hkle
  omega

end Erdos317Part2
