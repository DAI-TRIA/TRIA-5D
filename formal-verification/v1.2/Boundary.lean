import TRIA.Hierarchy.Worlds
open TRIAHierarchy
-- Examples only. No new named theorem in the 475-declaration count.
def initial (s : Status) : Config 1 := ⟨defaultWorld 1, 0, 1, s⟩
def expensive : Action := ⟨[0], 1⟩
def cheap : Action := ⟨[], 7⟩
#guard (stepAction expensive (initial .running)).status == .exhausted
#guard trace [expensive, cheap] (initial .running) == [(0,0),(7,1)]
#guard (run [expensive, cheap] (initial .running)).status == .running
#guard trace [cheap] (initial .hold) == [(7,1)]
#guard traceSeg [[expensive], [], [cheap]] (initial .running) == [(0,0),(7,1)]
