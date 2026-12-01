import Lean

set_option autoImplicit false

namespace HallWitness

/-- At a point, fixing the square and an odd power implies fixing the point itself.
The theorem applies to the nonnormal coset action once the period is known to be odd. -/
theorem fixedByOddPeriod {X : Type} (act : Nat → X → X) (p : X) (k : Nat)
    (identity : act 0 p = p)
    (compose : ∀ m n x, act (m + n) x = act m (act n x))
    (square : act 2 p = p) (odd : act (2 * k + 1) p = p) : act 1 p = p := by
  have allEven (n : Nat) : act (2 * n) p = p := by
    induction n with
    | zero => simpa using identity
    | succ n h =>
      rw [show 2 * (n + 1) = 2 + 2 * n by omega, compose, h, square]
  have oddOrder := odd
  rwa [Nat.add_comm (2 * k) 1, compose, allEven] at oddOrder

end HallWitness

#print axioms HallWitness.fixedByOddPeriod
