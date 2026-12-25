edge(a,b,2). edge(a,c,1). edge(c,b,1). edge(b,g,4). edge(c,g,9).
h(a,5). h(b,3). h(c,4). h(g,0).
astar(S,G,P,C) :- h(S,H), search([H-0-[S]],G,R,C), reverse(R,P).
search([_-C-[G|T]|_],G,[G|T],C).
search([_-C-[N|T]|Q],G,P,Cost) :-
    findall(F-C1-[X,N|T], (edge(N,X,W), \+ member(X,[N|T]),
        C1 is C+W, h(X,H), F is C1+H), New),
    append(Q,New,All), sort(All,Sorted), search(Sorted,G,P,Cost).
% ?- astar(a,g,P,C).
