% SWI-Prolog random/1. Two peaks, with the global peak at 8.
:- use_module(library(random)).
score(X,S) :- S is max(6-(X-2)*(X-2), 12-(X-8)*(X-8)).
neighbor(X,Y) :- between(0,1,B), (B=0 -> Y is X-1 ; Y is X+1),
    Y >= 0, Y =< 10.
hill(X,B) :- score(X,S), (neighbor(X,Y), score(Y,T), T>S -> hill(Y,B) ; B=X).
anneal(X,0,_,Best,Best) :- X >= 0.
anneal(X,N,T,B0,B) :- N>0, random(R),
    (R<0.5 -> Y is X-1 ; Y is X+1),
    ( Y>=0, Y=<10, score(X,S), score(Y,S1), random(U),
      (S1>=S ; U < exp((S1-S)/T)) -> Z=Y ; Z=X ),
    score(Z,SZ), score(B0,SB), (SZ>SB -> B1=Z ; B1=B0),
    N1 is N-1, T1 is max(0.1,T*0.98), anneal(Z,N1,T1,B1,B).
demo(H,A) :- hill(2,H), anneal(2,500,10.0,2,A).
% ?- demo(H,A). Annealing is stochastic and may miss the global optimum.
