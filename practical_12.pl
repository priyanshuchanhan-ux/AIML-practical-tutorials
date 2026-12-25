queens(N, Q) :- integer(N), N>=0, place(N, [], Q).
place(N, Q, Q) :- length(Q,N).
% Place one queen per column; list stores rows in reverse column order.
place(N, Acc, Q) :- N>0, length(Acc,K), K<N,
    between(1,N,Row), safe(Row,Acc,1), place(N,[Row|Acc],Q).
safe(_,[],_).
safe(R,[H|T],D) :- R =\= H, abs(R-H) =\= D,
    D1 is D+1, safe(R,T,D1).
% ?- queens(4, Q).
