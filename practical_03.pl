my_append([], B, B).
my_append([H|T], B, [H|R]) :- my_append(T, B, R).
my_reverse([], []).
my_reverse([H|T], R) :- my_reverse(T, X), my_append(X, [H], R).
my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).
my_length([], 0).
my_length([_|T], N) :- my_length(T, M), N is M+1.
% ?- my_append([1,2], [3], R).
% ?- my_reverse([1,2,3], R).
% ?- my_member(2, [1,2,3]).
% ?- my_length([a,b,c], N).
