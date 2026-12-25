% Maximize f(X) = -(X-3)^2 + 10 over integer neighbors.
score(X, S) :- S is 10-(X-3)*(X-3).
climb(X, Best, Score) :- score(X,S), L is X-1, R is X+1,
    score(L,SL), score(R,SR),
    ( SL > S, SL >= SR -> climb(L,Best,Score)
    ; SR > S -> climb(R,Best,Score)
    ; Best=X, Score=S ).
% ?- climb(0, X, S).
