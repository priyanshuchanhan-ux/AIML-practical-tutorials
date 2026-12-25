edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,f). edge(e,f).
neighbor(A,B) :- edge(A,B).
neighbor(A,B) :- edge(B,A).
shortest_path(Start, Goal, Path) :- bfs([[Start]], Goal, Rev), reverse(Rev, Path).
bfs([[Goal|T]|_], Goal, [Goal|T]).
bfs([[N|T]|Q], Goal, Path) :-
    findall([X,N|T], (neighbor(N,X), \+ member(X,[N|T])), Next),
    append(Q, Next, Q1), bfs(Q1, Goal, Path).
% ?- shortest_path(a, f, P).
