% Name: Arif Ansari | ERP:- 10268
% Practical 9: Hill Climbing - maximise f(x) = 50 - (x-7)^2, x integer in [0,20]
:- initialization(main, main).

f(X, Y) :- Y is 50 - (X - 7) ** 2.

neighbour(X, N) :- (N is X - 1 ; N is X + 1), N >= 0, N =< 20.

climb(X, Best) :-
    f(X, V),
    findall(VN-N, (neighbour(X, N), f(N, VN)), L),
    max_member(VB-B, L),
    format("x = ~w, f(x) = ~w~n", [X, V]),
    ( VB > V -> climb(B, Best) ; Best = X ).

main :- climb(0, X), f(X, V), format("Optimum: x = ~w, f(x) = ~w~n", [X, V]).
