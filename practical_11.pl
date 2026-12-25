adj(a,b). adj(a,c). adj(b,c). adj(b,d). adj(c,d).
color(red). color(green). color(blue).
solve([a-A,b-B,c-C,d-D]) :-
    color(A), color(B), color(C), color(D),
    valid([a-A,b-B,c-C,d-D]).
valid(L) :- \+ (adj(X,Y), member(X-C,L), member(Y-C,L)).
% ?- solve(L).
