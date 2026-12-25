student(anya).
student(rahul).
course(ai).
course(python).
enrolled(anya, ai).
enrolled(rahul, python).
studies(S, C) :- student(S), course(C), enrolled(S, C).
% Query: ?- studies(anya, C).
