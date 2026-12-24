% Name: Arif Ansari | ERP:- 10268
% Practical 12: N-Queens using backtracking
:- initialization(main, main).

queens(N, Qs) :- numlist(1, N, Rows), place(Rows, [], Qs).

place([], Qs, Qs).
place(Rows, Placed, Qs) :-
    select(Q, Rows, Rest),
    safe(Q, Placed, 1),
    place(Rest, [Q|Placed], Qs).

safe(_, [], _).
safe(Q, [P|Ps], D) :- abs(Q - P) =\= D, D1 is D + 1, safe(Q, Ps, D1).

show(N, Q) :- forall(between(1, N, C),
                     ( C =:= Q -> write('Q ') ; write('. ') )), nl.

main :-
    N = 8, once(queens(N, Qs)),
    format("Solution for ~w queens: ~w~n", [N, Qs]),
    maplist(show(N), Qs),
    findall(S, queens(N, S), All), length(All, Count),
    format("Total solutions: ~w~n", [Count]).
