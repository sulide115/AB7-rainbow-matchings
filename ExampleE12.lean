import ABRapidProof
import CheckE12
import ABHalfExact
set_option autoImplicit false
namespace AB.Trace

theorem exampleE12 :
    Excluded ⟨8,8,[8,8,8,8,8,8],8,5,2,7⟩
      [⟨0,0,1⟩,⟨1,1,2⟩,⟨2,3,4⟩,⟨3,4,5⟩,⟨4,6,6⟩,⟨5,7,7⟩] :=
  Rapid.tested (str := LogE12.source) (u := 8) (v := 8) LogE12.accept

end AB.Trace
#print axioms AB.Trace.exampleE12
#print axioms AB.Half.lower
#print axioms AB.Half.six
