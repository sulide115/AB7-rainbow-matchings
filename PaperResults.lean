import ABCheckpoint308
import ABHalfExact

set_option autoImplicit false
namespace AB.Paper

theorem sharp : AB.Trace.SharpSeven := AB.Trace.Run.Stage308.seven

theorem mixed : AB.MixedSix 3 :=
  AB.mixedSix_of_exact (by decide)
    (AB.Unequal.exact_of_board (AB.Trace.PinB.reduction AB.Trace.Run.PackedB165.complete))

theorem seven {C X Y : Type} [Fintype C] (hc : Fintype.card C = 7)
    {D : C → Type} [∀ i, Fintype (D i)] (G : AB.Large C D X Y)
    (h : ∀ i, 8 ≤ Fintype.card (D i)) : G.Rainbow :=
  AB.at_least AB.Trace.Run.Stage308.upper hc G h

theorem obstruction {n k : Nat} (h : 2*k+2 ≤ n) : AB.Half.Failure n k :=
  AB.Half.lower h

theorem mixedLower : AB.Half.Failure 6 2 := AB.Half.six

end AB.Paper

#print axioms AB.Paper.sharp
#print axioms AB.Paper.mixed
#print axioms AB.Paper.seven
#print axioms AB.Paper.obstruction
#print axioms AB.Paper.mixedLower
