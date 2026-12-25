marks(anya, 92).
marks(rahul, 65).
marks(lee, 32).
topper(S) :- marks(S, M), M >= 80.
average(S) :- marks(S, M), M >= 40, M < 80.
failed(S) :- marks(S, M), M < 40.
% Assumed thresholds: topper >= 80, pass >= 40.
% ?- topper(S).
