arithmetic(A, B, Sum, Difference, Product, Quotient) :-
    B =\= 0, Sum is A+B, Difference is A-B,
    Product is A*B, Quotient is A/B.
factorial(0, 1).
factorial(N, F) :- integer(N), N > 0, M is N-1,
    factorial(M, T), F is N*T.
fibonacci(0, 0).
fibonacci(1, 1).
fibonacci(N, F) :- integer(N), N > 1, A is N-1, B is N-2,
    fibonacci(A, X), fibonacci(B, Y), F is X+Y.
fib_series(N, L) :- integer(N), N >= 0, fib_series_(N, 0, 1, L).
fib_series_(0, _, _, []).
fib_series_(N, A, B, [A|T]) :- N > 0, M is N-1, C is A+B,
    fib_series_(M, B, C, T).
% ?- arithmetic(8, 2, S, D, P, Q).
% ?- factorial(5, F).
% ?- fib_series(8, L).
