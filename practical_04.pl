class(monday, nine, mehta, ai, room101).
class(monday, eleven, shah, python, room102).
class(tuesday, nine, mehta, ai, lab1).
faculty(D, T, F) :- class(D, T, F, _, _).
subject(D, T, S) :- class(D, T, _, S, _).
classroom(D, T, R) :- class(D, T, _, _, R).
% ?- class(D, T, mehta, S, R).
% ?- classroom(monday, nine, R).
