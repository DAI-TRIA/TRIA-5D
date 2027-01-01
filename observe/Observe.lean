import Std
namespace Observe

-- An observation has a closed interval for each hypothesis.
-- Endpoints are integer ticks; the executable uses the same convention.
variable {H : Type}
structure Band (H : Type) where
  lo : H → Int
  hi : H → Int

def hit (b : Band H) (y : Int) (h : H) : Bool :=
  decide (b.lo h ≤ y ∧ y ≤ b.hi h)
def keep (xs : List H) (b : Band H) (y : Int) := xs.filter (hit b y)
theorem survives (xs : List H) (b : Band H) (y : Int) (h : H) :
    h ∈ keep xs b y ↔ h ∈ xs ∧ b.lo h ≤ y ∧ y ≤ b.hi h := by
  simp [keep,hit]
theorem sameBand (xs : List H) (b : Band H) (y : Int) {h k : H}
    (a : h ∈ xs) (c : k ∈ xs) (l : b.lo h = b.lo k) (r : b.hi h = b.hi k) :
    h ∈ keep xs b y ↔ k ∈ keep xs b y := by simp [survives,a,c,l,r]

-- Find a largest left endpoint of a nonempty finite list.
theorem lastStart (xs : List H) (f : H → Int) (ne : xs ≠ []) :
    ∃ t ∈ xs, ∀ h ∈ xs, f h ≤ f t := by
  induction xs with
  | nil => contradiction
  | cons x xs ih =>
    by_cases e : xs = []
    · subst xs; exact ⟨x,by simp,by simp⟩
    obtain ⟨t,a,m⟩ := ih e
    by_cases c : f x ≤ f t
    · refine ⟨t, List.mem_cons_of_mem _ a, ?_⟩
      intro h mh
      rcases List.mem_cons.mp mh with rfl|q
      · exact c
      · exact m h q
    · refine ⟨x, by simp, ?_⟩
      intro h mh
      rcases List.mem_cons.mp mh with rfl|q
      · exact Int.le_refl _
      · have := m h q; omega

theorem filterMono (l : List H) (p q : H → Bool)
    (inc : ∀ x ∈ l, p x = true → q x = true) :
    (l.filter p).length ≤ (l.filter q).length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have r := ih (fun x m => inc x (List.mem_cons_of_mem _ m))
    have u := inc a (by simp)
    cases hp : p a <;> cases hq : q a <;>
      simp [hp,hq] at u ⊢ <;> omega

def peak (xs : List H) (f : H → Nat) :=
  xs.foldr (fun h n => max (f h) n) 0
theorem peakBound (xs : List H) (f : H → Nat) (n : Nat) :
    peak xs f ≤ n ↔ ∀ h ∈ xs, f h ≤ n := by
  induction xs with
  | nil => simp [peak]
  | cons a l ih =>
    change max (f a) (peak l f) ≤ n ↔ _
    simp [Nat.max_le,ih]
def worst (xs : List H) (b : Band H) :=
  peak xs (fun t => (keep xs b (b.lo t)).length)

-- Completeness of the finite endpoint scan, including empty outcomes.
theorem upper (xs : List H) (b : Band H) (y : Int) :
    (keep xs b y).length ≤ worst xs b := by
  by_cases emp : keep xs b y = []
  · simp [emp]
  obtain ⟨t,mt,m⟩ := lastStart _ b.lo emp
  obtain ⟨a,l,_⟩ := (survives ..).mp mt
  apply Nat.le_trans _ ((peakBound xs (fun k => (keep xs b (b.lo k)).length)
    (worst xs b)).mp (Nat.le_refl _) t a)
  apply filterMono
  intro h mh ok
  have r := m h (List.mem_filter.mpr ⟨mh,ok⟩)
  simp [hit] at ok ⊢
  omega
theorem exactWorst (xs : List H) (b : Band H) (n : Nat) :
    worst xs b ≤ n ↔ ∀ y, (keep xs b y).length ≤ n := by
  constructor
  · exact fun c y => Nat.le_trans (upper xs b y) c
  · intro c; exact (peakBound ..).mpr (fun t _ => c (b.lo t))
theorem noGrowth (xs : List H) (b : Band H) : worst xs b ≤ xs.length :=
  (exactWorst ..).mpr (fun _ => List.length_filter_le _ _)
theorem strict (xs : List H) (b : Band H) (y : Int) (g : worst xs b < xs.length) :
    (keep xs b y).length < xs.length := Nat.lt_of_le_of_lt (upper xs b y) g

inductive Verdict where | reject | hold | adopt
  deriving DecidableEq
def verdict [DecidableEq H] (s : List H) (h : H) :=
  if h ∈ s then (if s.length = 1 then Verdict.adopt else Verdict.hold)
  else Verdict.reject
theorem noFalsePick [DecidableEq H] {h t : H} {s : List H}
    (truth : t ∈ s) (pick : verdict s h = .adopt) : h = t := by
  have a : h ∈ s ∧ s.length = 1 := by
    unfold verdict at pick
    split at pick <;> simp_all
  match s with
  | [] => simp at truth
  | [_] => simp at truth a; exact a.trans truth.symm
  | _::_::_ => simp at a
theorem ambiguity [DecidableEq H] {h : H} {s : List H}
    (surv : h ∈ s) (many : 1 < s.length) : verdict s h = .hold := by
  simp [verdict,surv,show s.length ≠ 1 by omega]

abbrev Event (H : Type) := Band H × Int
def next (s : List H) (e : Event H) := keep s e.1 e.2
theorem retained (xs : List H) (es : List (Event H)) (t : H) (old : t ∈ xs)
    (ok : ∀ e ∈ es, hit e.1 e.2 t = true) : t ∈ es.foldl next xs := by
  induction es generalizing xs with
  | nil => exact old
  | cons e es ih =>
    exact ih _ (List.mem_filter.mpr ⟨old,ok e (by simp)⟩)
      (fun f m => ok f (List.mem_cons_of_mem _ m))
def good (s : List H) : List (Event H) → Prop
  | [] => True
  | e::es => worst s e.1 < s.length ∧ good (next s e) es
theorem descent (s : List H) (es : List (Event H)) (g : good s es) :
    (es.foldl next s).length + es.length ≤ s.length := by
  induction es generalizing s with
  | nil => simp
  | cons e es ih =>
    have k := ih _ g.2
    have r : (next s e).length < s.length := strict s e.1 e.2 g.1
    rw [List.foldl_cons,List.length_cons]
    omega
theorem resolves (s : List H) (es : List (Event H)) (t : H) (old : t ∈ s)
    (ok : ∀ e ∈ es, hit e.1 e.2 t = true) (g : good s es)
    (enough : s.length ≤ es.length + 1) : es.foldl next s = [t] := by
  have k := descent s es g
  have m := retained s es t old ok
  generalize es.foldl next s = z at *
  cases z with
  | nil => simp at m
  | cons h l =>
    have u : l.length = 0 := by simp at k; omega
    have e : l = [] := by simpa using u
    subst l; simp at m; simp [m]

-- Ratios compared exactly by cross multiplication.
structure Score where
  gap : Nat
  noise : Nat
  cost : Nat
def le (a b : Score) := a.gap * (b.noise*b.cost) ≤ b.gap * (a.noise*a.cost)
def scale (k : Nat) (a : Score) : Score := ⟨k*a.gap,k*a.noise,a.cost⟩
theorem unitOrder (a b : Score) (k j : Nat) (p : 0 < k) (q : 0 < j) :
    le (scale k a) (scale j b) ↔ le a b := by
  have u : 0 < k*j := Nat.mul_pos p q
  unfold le
  simp only [scale]
  rw [show k*a.gap*(j*b.noise*b.cost) = k*j*(a.gap*(b.noise*b.cost)) by ac_rfl,
      show j*b.gap*(k*a.noise*a.cost) = k*j*(b.gap*(a.noise*a.cost)) by ac_rfl]
  exact ⟨fun h => Nat.le_of_mul_le_mul_left h u,Nat.mul_le_mul_left _⟩
theorem noisePenalty (a : Score) (n : Nat) (h : a.noise ≤ n) :
    le {a with noise := n} a := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ h)
theorem costPenalty (a : Score) (c : Nat) (h : a.cost ≤ c) :
    le {a with cost := c} a := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h)

end Observe

namespace Observe
variable {H : Type}
def affine (b : Band H) (k d : Int) : Band H :=
  ⟨fun i => k*b.lo i+d, fun i => k*b.hi i+d⟩
theorem affineLe (x y k d : Int) (p : 0 < k) :
    k*x+d ≤ k*y+d ↔ x ≤ y := by
  constructor
  · intro h; exact Int.le_of_mul_le_mul_left (show k*x ≤ k*y by omega) p
  · intro h; have := Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt p); omega
theorem affineKeep (xs : List H) (b : Band H) (k d y : Int) (p : 0 < k) :
    keep xs (affine b k d) (k*y+d) = keep xs b y := by
  have z : hit (affine b k d) (k*y+d) = hit b y := by
    funext i
    simp only [hit,affine,affineLe _ _ k d p]
  simp only [keep,z]
theorem affineWorst (xs : List H) (b : Band H) (k d : Int) (p : 0 < k) :
    worst xs (affine b k d) = worst xs b := by
  have e : (fun t => (keep xs (affine b k d) ((affine b k d).lo t)).length) =
      (fun t => (keep xs b (b.lo t)).length) := by
    funext t; exact congrArg List.length (affineKeep xs b k d (b.lo t) p)
  unfold worst; rw [e]
theorem noCertificate (s : List H) (b : Band H) (h : s ≠ [])
    (no : ¬ worst s b < s.length) : ∃ y, keep s b y = s := by
  apply Classical.byContradiction; intro bad
  have n : 0 < s.length := by cases s <;> simp_all
  have ub : worst s b ≤ s.length-1 := by
    apply (exactWorst ..).mpr
    intro y
    have lt := List.length_filter_le (hit b y) s
    have neq : (keep s b y).length ≠ s.length :=
      fun eq => bad ⟨y,(List.filter_sublist s).eq_of_length eq⟩
    unfold keep at *
    omega
  omega
theorem commonReading (s : List H) (b : Band H) (y : Int)
    (ok : ∀ h ∈ s, hit b y h = true) : worst s b = s.length := by
  have eq : keep s b y = s := List.filter_eq_self.mpr ok
  have u := upper s b y
  rw [eq] at u
  exact Nat.le_antisymm (noGrowth ..) u
end Observe

namespace Observe
variable {H : Type}
structure Sensor (H : Type) where
  band : Band H
  price : Nat
  priced : 0 < price
def gain (s : List H) (o : Sensor H) := s.length - worst s o.band
def beats (s : List H) (a b : Sensor H) :=
  gain s a * b.price ≤ gain s b * a.price
def best (s : List H) (a : Sensor H) (xs : List (Sensor H)) : Sensor H :=
  match xs with
  | [] => a
  | x::rest =>
    let win := best s x rest
    if gain s win * a.price ≤ gain s a * win.price then a else win
theorem beatsTrans (s : List H) {a b c : Sensor H}
    (u : beats s a b) (v : beats s b c) : beats s a c := by
  unfold beats at *
  apply Nat.le_of_mul_le_mul_left _ b.priced
  calc
    _ = c.price * (gain s a * b.price) := by ac_rfl
    _ ≤ c.price * (gain s b * a.price) := Nat.mul_le_mul_left _ u
    _ = a.price * (gain s b * c.price) := by ac_rfl
    _ ≤ a.price * (gain s c * b.price) := Nat.mul_le_mul_left _ v
    _ = _ := by ac_rfl
theorem winner (s : List H) (a : Sensor H) (xs : List (Sensor H)) :
    best s a xs ∈ a::xs ∧ ∀ o ∈ a::xs, beats s o (best s a xs) := by
  induction xs generalizing a with
  | nil => simp [best,beats]
  | cons x xs ih =>
    obtain ⟨m,q⟩ := ih x
    rw [best]
    split
    next h =>
      refine ⟨by simp, ?_⟩
      intro o u
      rcases List.mem_cons.mp u with rfl|z
      · exact Nat.le_refl _
      · exact beatsTrans s (q o z) h
    next h =>
      refine ⟨List.mem_cons_of_mem _ m, ?_⟩
      intro o u
      rcases List.mem_cons.mp u with rfl|z
      · exact Nat.le_of_not_le h
      · exact q o z
theorem bestProgress (s : List H) (a : Sensor H) (xs : List (Sensor H))
    (o : Sensor H) (m : o ∈ a::xs) (pos : 0 < gain s o) (y : Int) :
    (keep s (best s a xs).band y).length < s.length := by
  have b := (winner s a xs).2 o m
  have g := Nat.lt_of_lt_of_le (Nat.mul_pos pos (best s a xs).priced) b
  apply strict
  have z : gain s (best s a xs) ≠ 0 := by
    intro e; rw [e,Nat.zero_mul] at g; omega
  unfold gain at z; omega
theorem correctTrace [DecidableEq H] (s : List H) (es : List (Event H))
    (h t : H) (old : t ∈ s) (ok : ∀ e ∈ es, hit e.1 e.2 t = true)
    (a : verdict (es.foldl next s) h = .adopt) : h = t :=
  noFalsePick (retained s es t old ok) a
end Observe
#print axioms Observe.survives
#print axioms Observe.sameBand
#print axioms Observe.lastStart
#print axioms Observe.filterMono
#print axioms Observe.peakBound
#print axioms Observe.upper
#print axioms Observe.exactWorst
#print axioms Observe.noGrowth
#print axioms Observe.strict
#print axioms Observe.noFalsePick
#print axioms Observe.ambiguity
#print axioms Observe.retained
#print axioms Observe.descent
#print axioms Observe.resolves
#print axioms Observe.unitOrder
#print axioms Observe.noisePenalty
#print axioms Observe.costPenalty
#print axioms Observe.affineLe
#print axioms Observe.affineKeep
#print axioms Observe.affineWorst
#print axioms Observe.noCertificate
#print axioms Observe.commonReading
#print axioms Observe.beatsTrans
#print axioms Observe.winner
#print axioms Observe.bestProgress
#print axioms Observe.correctTrace

-- v1.2: match the finite scan to worst-case version-space reduction.
namespace Observe
variable {H : Type}
def guarantees (s : List H) (o : Sensor H) (k : Nat) : Prop :=
  ∀ y, keep s o.band y ≠ [] → k ≤ s.length - (keep s o.band y).length

theorem exactGuarantee (s : List H) (o : Sensor H)
    (valid : ∃ z, keep s o.band z ≠ []) (k : Nat) :
    guarantees s o k ↔ k ≤ gain s o := by
  unfold guarantees gain
  constructor
  · intro g
    obtain ⟨z,hz⟩ := valid
    have u := g z hz
    have m : worst s o.band ≤ s.length - k := by
      apply (exactWorst ..).mpr
      intro y
      by_cases h : keep s o.band y = []
      · simp [h]
      · have a := g y h
        have f : (keep s o.band y).length ≤ s.length := List.length_filter_le _ _
        omega
    omega
  · intro h y _
    have m := upper s o.band y
    omega

theorem bestGuarantee (s : List H) (a : Sensor H) (xs : List (Sensor H))
    (valid : ∀ o ∈ a::xs, ∃ z, keep s o.band z ≠ []) :
    let b := best s a xs
    b ∈ a::xs ∧ guarantees s b (gain s b) ∧
      ∀ o ∈ a::xs, ∀ k, guarantees s o k → k * b.price ≤ gain s b * o.price := by
  obtain ⟨m,w⟩ := winner s a xs
  refine ⟨m, (exactGuarantee _ _ (valid _ m) _).mpr (Nat.le_refl _), ?_⟩
  intro o mo k hg
  exact Nat.le_trans (Nat.mul_le_mul_right _ ((exactGuarantee _ _ (valid o mo) k).mp hg)) (w o mo)
end Observe
#print axioms Observe.exactGuarantee
#print axioms Observe.bestGuarantee
