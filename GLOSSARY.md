# Rating-Aware Chess Review

A game review that judges each move against what players at a given rating would realistically find, not only against perfect engine play.

## Language

**Engine verdict**:
The label a move gets when judged against perfect play (blunder, mistake, miss, good, best, great, brilliant).
_Avoid_: Objective rating, Stockfish label, real verdict

**Level verdict**:
The label a move gets when judged against what a player at a given rating would realistically find in reply.
_Avoid_: Human verdict, practical rating, adjusted verdict

**Safe-until rating**:
The rating above which opponents usually punish a move; below it the move is practically fine.
_Avoid_: Threshold, cutoff rating, break-even rating
