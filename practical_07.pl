edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(e,g). edge(d,g).
h(a,5). h(b,4). h(c,2). h(d,3). h(e,1). h(g,0).
greedy(Start, Goal, Path) :- greedy_q([[Start]], Goal, R), reverse(R, Path).
greedy_q([[G|T]|_], G, [G|T]).
greedy_q([[N|T]|Q], G, P) :-
    findall(H-[X,N|T], (edge(N,X), \+ member(X,[N|T]), h(X,H)), New),
    findall(H-[X|R], (member([X|R],Q), h(X,H)), Old),
    append(Old, New, All), keysort(All, Sorted),
    findall(V, member(_-V,Sorted), Q1), greedy_q(Q1,G,P).
% ?- greedy(a,g,P).
