# Formal Verification of the TRIA 5D Model

Checkpoint equivalence and determinism in resource-bounded finite hierarchies

DAI-TRIA · 2027-01-01 · v1.2

[DOI 10.5281/zenodo.25861514](https://doi.org/10.5281/zenodo.25861514)

## 01 Abstract

Can a computation be split at arbitrary action boundaries without changing its result? We study a typed fifth coordinate in TRIA and a finite tree of execution states in Lean 4. We call each such tree a world.

At every finite depth, inserting valid checkpoint round trips between segments preserves the final configuration and the entire trace of post-step observations. Canonical reservation removes dependence on presentation order under scarce budgets. Recording a suspension status alone, however, need not prevent the next transition.

> 475 = 93 Tetra4D + 166 Compute5D + 216 Hierarchy

Counts include auxiliary lemmas and counterexamples. The 5D and hierarchy modules account for 382 declarations. We rebuilt all modules under Lean 4.14.0 and repeated the axiom audit. Each result belongs to a specified abstract model. End-to-end correctness of the Rust implementation remains open.

### Reading guide

Sections 2–7 cover arithmetic, records and observation. Sections 8–12 develop execution rules and counterexamples. Sections 13–14 address implementation evidence and reproduction.

## 02 Model and implementation

### Formalization method and trust boundary

Lean's dependent type theory distinguishes definitions and propositions, and its kernel checks proof terms against their types [1,2]. We transcribe proto29 semantics into unbounded Int/Nat, finite tags and lists. This is neither automatic extraction of Rust nor verification of its compiler.

For model M, implementation I, and abstraction map alpha, one deterministic lockstep refinement could be established by alpha(step_I(x,u)) = step_M(alpha(x),u), together with appropriate initial-state and observation relations [3]. General refinement may allow stuttering or auxiliary state. The present theorems are equations, inequalities and implications internal to M. no implementation refinement relation is proved here.

The model defines truncating division and remainder to align with Rust's rounding toward zero rather than Lean's ordinary integer division convention, proving the reconstruction identity a = b × tdiv(a,b) + tmod(a,b). Floating-to-fixed conversion and machine overflow are abstracted away. correspondence is conditional on bounded arithmetic.

### Notation and typed domains

Definition 1. Let T={−1,0,+1} be the ternary logic domain, distinct from the later signal type Sigma=Valid(Z) disjoint union {Hold,Short,Miss}. Z denotes integers. Option(Z)=Some(Z) disjoint union {None}. Valid zero, None and the three non-value tags are distinct objects.

Definition 2. S=Fin(8)={0,…,7}, f(n)=n mod 8 and g(s)=s.val. A record is R=(x,y,z,t,s,p) in Z^4 × N^2, projection pi4(R)=(x,y,z,t). Record5D.s is a natural number. only the separate Axis5 type is Fin(8). Do not conflate the record bound s<256 with the eight-axis tags.

Definition 3. A single RC channel C=Z×Z has state x and carried remainder r. Six channels form Fin(6)→C. Parameters n,d,u are integer numerator, denominator and target. The construction is an integer transition model, not a physical circuit.

Definition 4. B={0,…,255}. B* comprises finite byte sequences. ++ denotes concatenation, |L| length, L[i]? optional lookup, take/drop prefix/suffix operations. The byte-level record theorems use the range predicate P=RecordInRange.

## 03 Integer state and conservation

### Signal and axis theorems

Theorem A. For v in Z and s in Sigma, toOption(s)=Some(v) iff s=Valid(v). The definition maps only the Valid constructor to Some(v). the remaining three constructors map to None. Case analysis on the four constructors proves both implications. Lean: SignalVal.toOption_eq_some_iff.

Counterexample: Valid(0) produces Some(0), unlike Hold's None. Conversely Hold, Short and Miss all map to None, so this observation is not an injective encoding of every state. It proves neither lossless conversion of all tags nor a closed algebra of signal operations.

Theorem B. For n in N, g(f(n))=n mod 8, n & 7=n mod 8, and f(n+8)=f(n). For s in Fin(8), f(g(s))=s. The first identities follow by definition and the low-three-bit remainder lemma. the last follows from s<8. Lean: Axis5.toNat_fromNat, mask_eq_mod, fromNat_periodic, fromNat_toNat.

Corollary: 1 and 9 map to the same tag. the map is not injective over N. pi4(R[s←s'])=pi4(R) is definitional equality. The projection discards the tag, not the four retained components. this does not express a physical spatial law or invariance under arbitrary operations.

### Integer RC transition and conservation

For a physically meaningful denominator assume d>0. Let q=tdiv(z,d)=sgn(z) floor(|z|/d) (zero maps to zero) and tmod(z,d)=z−dq. This is defined over unbounded integers with truncation toward zero.

One tick sets z=n x+(d−n)u+r, x'=tdiv(z,d), r'=z−d x'. Conservation: d x'+r'=n x+(d−n)u+r. Substitute r' and cancel d x'. Lean rcStep_conservation. Subtract du and write e=x−u to obtain d e'+r'=n e+r (rcStep_error_eq). Both formal identities themselves hold over Int without d>0.

Remainder bound (rcStep_rem_abs_lt): if d>0, then −d<r'<d. For z≥0, quotient/remainder gives 0≤z−dq<d. for z<0, the truncation convention gives −d<z−dq≤0. Information discarded from the quotient remains in the remainder for the next update.

Fixed point (rcStep_fixed_point): under d>0, x=u and r=0, z=du, q=u, r'=0. Therefore C'=C. The remainder bound and fixed point require d>0. Conservation is not a proof of general convergence, arbitrary parameter stability or finite-width safety.

## 04 Carried remainders and decoding

### Induction for the zero-deadband theorem

Theorem C (rc_zero_deadband). For natural N>0, d=N, n=N−1, u=1 and initial (x0,r0)=(0,0), the Nth iterate is (xN,rN)=(1,0). This is a single quantization-unit response under specific hypotheses, not a theorem for arbitrary tiny signals or initial states.

Lemma: for 0≤k<N, (xk,rk)=(0,k). At k=0 this is the initial state. If k+1<N, the induction hypothesis gives z=(N−1)0+(N−(N−1))1+k=k+1. 0≤z<N implies q=0 and r'=k+1. At k=N−1, the next z=N, so q=1, r'=0. This also covers N=1.

Example for N=4. tick 0:(0,0), 1:(0,1), 2:(0,2), 3:(0,3), 4:(1,0). In a distinct model that discards the remainder after each tick, q=floor(1/4)=0 and a zero initial state never advances. This illustrates the role of carry under these special conditions. it is not a physical measurement.

Six-channel locality (rc6Step_channel_local): with common n,d, equality of the selected channel's state/remainder and target implies equality of its update. If every channel equals its target with remainder zero and d>0, the whole vector is fixed (rc6Step_fixed_point). Product-model locality does not establish physical processor parallelism or timing.

### Reversible encoding: left inverse and scope

General proposition. Let encoder E:D→B* and decoder F:B*→Option(D×B*) satisfy F(E(x)++t)=Some(x,t) for all x in D and tails t. Then E is injective: if E(x)=E(y), apply F with t=[]. equality of Some pairs reduces to x=y by constructor injectivity.

Tail preservation is stronger for streaming composition than merely F(E(x))=x: encodings can be concatenated and decoded in sequence. It does not establish E(F(b))=b for arbitrary byte strings. A noncanonical accepted encoding may decode to the same value but re-encode to the shorter canonical form. Left inverse, two-sided inverse and canonicality are distinct.

Record predicate P: −32768≤x,y,z≤32767, 0≤t≤65535, 0≤s<256, 0≤p<2^32. These are finite record-field bounds, not a lossless representation theorem for arbitrary floating geometry or LLM weights. Theorems about encoder-produced structures are distinct from validation for arbitrary hostile or corrupt input.

## 05 Variable-length integers and deltas

### Varint recursion, inversion and failure

Represent natural v in base 128. E(v)=[v] when v<128. otherwise E(v)=[128+(v mod 128)] ++ E(floor(v/128)). The recursive argument is strictly smaller, establishing termination. The final byte is below 128. continuation bytes occupy 128..255.

For 0≤v<2^32 there are at most five digits. Repeated quotient decomposition v=128q+r with 0≤r<128 supplies the digits. The accumulation/reconstruction lemma gives v. as v is within 32-bit range, final reduction modulo 2^32 preserves it. Thus decodeVarint(E(v)++t)=Some(v,t), the theorem decodeVarint_encodeVarint. Length and encoder injectivity have separate lemmas.

For byte-valid lists bs, decodeVarint(bs)=None iff every b in take(5,bs) satisfies b≥128. The quantifier covers the existing first at most five bytes. an empty list or truncated continuation sequence also fails. A terminal byte permits acceptance, but accepted encodings need not be canonical.

Boundary examples: 0→[0], 127→[127], 128→[128,1]. Empty and [128] fail. [128,0] is an accepted noncanonical zero. its canonical re-encoding is [0]. A left inverse and preserved suffix are not general malformed-input robustness.

### Delta records and sequential composition

Define integer delta D(a,b)=None if a=b, else Some(b−a). Reconstruction A(a,None)=a and A(a,Some(d))=a+d yields A(a,D(a,b))=b by case split and additive cancellation. Tag changes carry the value. payload difference is the abstract XOR model with p xor (p xor q)=q.

Map signed integers to naturals by Z(v)=2v if v≥0 and −2v−1 if v<0. The inverse splits even/odd values. arithmetic case analysis proves Z^{-1}(Z(v))=v and Z(Z^{-1}(u))=u. Lean: unzigzag_zigzag and zigzag_unzigzag.

Fieldwise inversion yields decodeDelta(prev,encodeDelta(prev,cur))=cur (encodeDelta_roundtrip). If prev and cur satisfy P, the byte-level theorem decodeDeltaBytes_encodeDeltaBytes returns cur and the untouched tail. The bounded-field premises matter for the finite byte representation.

Inductive sequence step: requesting zero deltas leaves the input tail intact. For a nonempty sequence, invert the first delta to obtain cur and the remaining bytes. apply the induction hypothesis to the remaining records with cur as the previous value. This composes the one-record inverse into a finite-sequence inverse.

## 06 Indexed reconstruction

### Chunks and the index construction

For nonempty C=[r0,…,r_{m−1}], write E_C(C) for raw first record concatenated with subsequent delta encodings. First-record inversion and the preceding induction give decodeChunk(|C|,E_C(C)++t)=Some(C,t). Lean decodeChunk_encodeChunk assumes C≠[] and P(r) for every r in C.

Divide a list R at effective width k=max(8,k_req) into C0,…,C_{m−1}. splitRecords_flatten states concat(Cj)=R. splitRecords_chunk_bounds establishes nonempty chunks of length at most k. Empty input gives empty chunks. Neither missing nor duplicated records are introduced by the partition.

Let Lj=|E_C(Cj)| and Oj=sum_{i<j} Li. Then O0=0, Oj+1=Oj+Lj. The original offsetsFrom_pairwise theorem proves nondecreasing offsets (≤) for general length lists. For generated nonempty chunks, Lj>0 gives strict increase as a mathematical corollary. For blob=concat E_C(Cj), drop(Oj,blob)=E_C(Cj)++later bytes (blob_drop_offset, compress_offset_points_at_chunk).

This construction proves an index made by the model's encoder is consistent. It does not certify arbitrary damaged offsets or blobs, external format interoperability, fixed-width offset overflow, or the runtime memory layout.

### Whole and partial retrieval theorems

Theorem D (compress_decompress). For list R with P(r) for every r in R, given the chunk cardinalities, decodeChunks of the generated blob equals Some(R,[]). Compose the flattening lemma with each chunk's tail-preserving inverse by induction on the chunk list. Whole decode is a Lean specification, not an existing whole-decoder Rust API.

Theorem E (get_compress). With P for all records and i<|R|, take j=floor(i/k), h=i mod k. i=jk+h, 0≤h<k. The partition-lookup lemma implies Cj[h]=R[i]. The offset lemma gives the correct encoded chunk at Oj, and prefix decoding recovers the hth record. Hence get(compress(R,k_req),i)=R[i]?.

Theorem F (get_compress_eq_none_iff). For all r in R satisfying P, get(compress(R,k_req),i)=None iff |R|≤i. Within range use theorem E and list lookup returning Some. out of range use a separate failure lemma. The result is conditional on a generated structure, not arbitrary corrupt mem.

Example k=8: |R|=0 gives empty blob and offsets. |R|=8 gives offsets=[0]. |R|=9 yields two chunks and offsets=[0,L0], so i=8 addresses zero-based chunk 1 at h=0. These are mathematical index cases, not empirical compression benchmarks.

## 07 Choosing an observation

The 47 declarations in Hypothesis, Judge and Observe describe given hypotheses and measurements. Equal predictions entail equal judgments, which need not be HOLD. The bisection lemma places the midpoint in the interval and bounds the remaining width. Convergence to a true parameter needs additional assumptions.

### Overlap of closed intervals

Each hypothesis permits a closed interval of integer readings. Let C(y) count the intervals containing y. If any contain y, their largest left endpoint still belongs to all of them. Evaluating left endpoints therefore suffices to find the worst survivor count W. The empty list has W = 0.

> W = max C(y)     ·     g = n − W     ·     C(y) + g ≤ n

With [0,2], [2,4] and [5,7], the reading 2 retains two of three hypotheses. At least one is eliminated. Touching endpoints count as overlap.

For eligible candidates (safe flag set and g positive) with positive costs, selectBest_spec proves g(c) cost(b) ≤ g(b) cost(c) for every eligible c when b is returned. This optimizes a single decision. Retention of the truth requires an initial true candidate and readings within its interval.

## 08 Hierarchical state and local updates

We use 5D^5D as shorthand for nesting worlds. The depth n ranges over natural numbers. Each node carries a natural number. A representation map from concrete physical state or full five-coordinate records to these values remains unspecified.

> World 0 = ℕ     ·     World (n + 1) = ℕ × List (World n)

The empty path names the root. Child paths are lists of zero-based indices. A basic action adds a natural number at a path and costs its length plus one. A configuration c stores the world, used budget u, limit B and status.

### Isolation and accounting

For any path never targeted by the action list, isolation_any_depth preserves the lookup at that path. Induct on depth for one update. A shared child index reduces the proof to suffixes. Different indices use preservation of the other list elements. Induction over the program then composes the steps. The value at a parent can stay fixed while its subtree changes.

Given u ≤ B initially, run_resource preserves the bound. An unaffordable step leaves the world and usage unchanged. This scalar accounting has no calibrated conversion to allocated bytes or elapsed time.

## 09 Where can execution pause?

Let L be a list of program segments and c an initial configuration. At each boundary, save and restore the configuration before starting the next segment. Each action emits the pair (root value, cumulative usage).

> runSeg L c = run (flatten L) c
> traceSeg L c = trace (flatten L) c

The key identity is restore(checkpoint(c)) = c from restore_checkpoint. Structural encoding of the tree preserves each child list by induction on depth. Usage, limit and status are carried unchanged.

The empty segment list returns c and an empty trace. Run the first segment and cancel its checkpoint round trip. Apply the induction hypothesis to the tail and compose using run_append and trace_append. The conclusions are runSeg_eq_run_flatten and traceSeg_eq_trace_flatten.

### Scope

Empty segments are allowed and there is no fixed cap on the finite number of boundaries. Corrupt checkpoints, external I/O, process restarts and mid-operation snapshots lie outside this argument. Connecting this tree codec to the record bytes of Section 6 also requires a separate proof.

## 10 Deterministic reservation under scarcity

### What a status tag permits

Start with budget one, usage zero and zero-valued root and child. A child increment costs two. Adding seven to the root costs one. Boundary.lean checks the following transitions.

> running (0, 0)  →  exhausted (0, 0)  →  running (7, 1)

stepAction tests affordability without consulting the status tag. run continues down the list. An affordable action can also execute from hold. Enforced suspension needs an external guard. Inserting an empty segment between the actions preserves the same trace.

### Removing arrival order

Reservation orders requests by ascending numeric priority and then ascending ID. It skips requests that do not fit. For distinct IDs, permutations of the same snapshot produce the same canonical list. The same greedy function with the same budget yields the same accepted list (reserve_perm).

Maximality means no skipped request fits the remainder. With a budget of four and costs 3,2,2 in order, one request is accepted although two could fit. Transfer to actual execution requires agreement between declared and actual costs and a consistent snapshot.

## 11 Competing proposals and locality

### A single winning proposal

Arbitration filters for ADOPT, maximizes numeric priority and breaks ties by smaller proposer ID. With distinct IDs the unique winner gives winner_perm and arbitrate_perm. HOLD has no veto. Without an ADOPT candidate, a HOLD yields HOLD and otherwise the decision is REJECT.

Valid and distinct paths within the winning batch support simultaneous reflection of all writes. Duplicate paths give last-write wins and invalid paths need not change. The model charges no commit cost. Reservation prefers lower numbers and arbitration prefers higher ones. Preserving a common preference across both rules requires an explicit mapping.

### When updates commute

> Compat(a,b) ⇔ path(a) ≠ path(b)  ∨  f(a) ∘ f(b) = f(b) ∘ f(a)

A function reading only its target commutes with an update at a different path. At the same path, commuting functions suffice. Extending adjacent swaps to permutations gives equal final states with sufficient total budget. At a leaf commutativity is also necessary. Starting at one, increment and doubling give four or three depending on order.

Copying a child to the root and setting that child to 99 write different paths. The final root can still depend on which action reads first.

## 12 How depth affects waiting time

Fix branching factor b > 0 and a path p of depth D with every index below b. The nested round-robin phases correspond to base-b digits. Every window of b^D ticks includes a slot with the designated digits.

> 0 ≤ d < b^D     ·     HierGrant b demand supply (t + d) p

hierarchical_fair_window guarantees such an offset d when demand for p and supply persist on every tick of the window starting at t. Choosing a path with the last slot realizes the worst wait. hierarchical_bound_tight establishes sharpness.

### Examples and counterexamples

For b = 2 and D = 3 the window is eight ticks and the maximum wait is seven. At b = 6 and D = 10 the window reaches 60,466,176 ticks. An elapsed-time bound would require a duration per tick.

Suppose a path is scheduled only on even ticks while supply arrives only on odd ticks. Infinitely many supplies can miss every slot. misaligned_supply_starvation captures this failure. A weaker sufficient condition aligns supply with the required slots.

This guarantee belongs to the scheduler in isolation. Combining it with priority reservation requires a new argument for starvation freedom.

## 13 Refinement against the Rust core

The supplied refinement report [6] examines tria_nested_core v2.7.0. We reran the Lean checks. The following Rust observations come from that report and were not independently rerun for this edition.

### CE1　Lost parent updates

An older child snapshot can overwrite a parent that progressed after the fork, including its clock. A possible repair checks the parent generation and rejects or reevaluates stale proposals.

### CE2　A failed call can mutate state

After removal of a parent, adopting an orphan reportedly returns failure while changing the child verdict to ADOPT. A staged implementation could validate all references before committing changes.

### CE3–5　Suspension and resources

Reported cases include a step during HOLD, partial progress with a stale score and order dependence under scarcity. Section 10 shows why a status tag alone also fails to establish a lock in Lean. A refinement relation must specify which calls the host admits.

A refinement proof must relate initial states, transitions and observations, including failures. Later engine versions remain outside this analysis.

## 14 Reproduction and axiom audit

We counted lines beginning with theorem or lemma in TRIA, including helper lemmas and counterexamples. We mapped 475 unique names to source lines. Worlds added 38 to the earlier 259, followed by 178 further declarations.

> Tetra4D   93   ·   Compute5D   166   ·   Hierarchy   216

Compute5D comprises Basic 27, Varint 50, ChunkIndex 42, Hypothesis 5, Judge 13 and Observe 29. Hierarchy comprises Worlds 38, Reservation 38, Arbitration 73, Fairness 24 and GeneralTransition 43. No separate Observe paper count was added.

### Procedure

Extract the Lean archive into a clean directory and run sh verify.sh with Lean 4.14.0 on Linux x86-64. The 29 modules, root import and toolchain specification matched the supplied manifest. We removed an unused Batteries requirement, retaining the original proof text. The build succeeded with two unused-variable warnings in Hypothesis.

Every #print axioms result matched the supplied log. We found 77 with no dependencies, 98 using only propext, 219 using propext and Quot.sound, and 81 adding Classical.choice. The five additional #guard checks are outside the count.

THEOREM-LEDGER.tsv links names to source locations. Audit.lean contains the queries and Boundary.lean contains the suspension examples.

## 15 Conclusion and references

For a finite hierarchy the observation trace survives changes to checkpoint placement. Under scarcity a consistent reservation policy can restore deterministic selection. Read dependencies govern whether disjoint writes commute. The next refinement targets are enforced suspension, stale commits and composition of reservation with arbitration.

### References and evidence

[1] L. de Moura and S. Ullrich, The Lean 4 Theorem Prover and Programming Language, CADE 28, 2021, pp.625–635. https://doi.org/10.1007/978-3-030-79876-5_37

[2] Avigad et al., Theorem Proving in Lean 4, https://lean-lang.org/theorem_proving_in_lean4/ (official documentation. current edition differs from 4.14.0).

[3] M. Abadi and L. Lamport, The Existence of Refinement Mappings, LICS 1988. TCS 82(2), 253–284, 1991. https://doi.org/10.1016/0304-3975(91)90224-P

[4] DAI-TRIA, TRIA 6N-5D v1.0. [5] DAI-TRIA, TRIA Tetra-4D v1.2. https://github.com/DAI-TRIA/TRIA-6N-Architecture

[6] DAI-TRIA, VERIFICATION_LOG_475_20270101.md and REFINEMENT_NESTED_CORE.md, 1 January 2027. The latter is the supplied implementation audit. Independent Lean run logs accompany the reproduction archive.

[7] Lean official Validating a Lean Proof (https://lean-lang.org/doc/reference/latest/ValidatingProofs/) and Axioms (https://lean-lang.org/doc/reference/latest/Axioms/). Current docs explain methodology, not a 4.14 run. [8] WebAssembly Core Specification, Binary Values (https://webassembly.github.io/spec/core/binary/values.html): LEB128 is prior art. This model's noncanonical and high-bit acceptance behavior does not imply conformance/interoperability.

### Authorship and disclosure

DAI-TRIA directed the work and used GPT, Gemini, MUSE and Dots in design, implementation, verification, writing and translation. Both language editions report the same study. This preprint has not undergone external peer review.

