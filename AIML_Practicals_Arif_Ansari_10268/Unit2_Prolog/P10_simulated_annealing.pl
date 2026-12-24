% Name: Arif Ansari | ERP:- 10268
% Practical 10: Simulated Annealing compared with Hill Climbing
:- initialization(main, main).

% Landscape with a local maximum (x=2, value 7) and global maximum (x=8, value 15)
values([1,4,7,5,3,6,9,12,15,10,4]).

f(X, V) :- values(L), nth0(X, L, V).
valid(X) :- f(X, _), !.
neighbour(X, N) :- random_member(D, [-1,1]), N0 is X + D,
                   ( N0 >= 0, valid(N0) -> N = N0 ; N is X - D ).

hill(X, B) :-
    f(X, V),
    findall(VN-N, ((N is X-1 ; N is X+1), N >= 0, f(N, VN)), L),
    max_member(VM-M, L),
    ( VM > V -> hill(M, B) ; B = X ).

anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best0, Best) :-
    neighbour(X, N), f(X, V), f(N, VN), D is VN - V,
    ( (D > 0 ; random_float < exp(D / T)) -> X1 = N ; X1 = X ),
    f(X1, V1), f(Best0, VB),
    ( V1 > VB -> Best1 = X1 ; Best1 = Best0 ),
    T1 is T * 0.99,
    anneal(X1, T1, Best1, Best).

trial(S) :- anneal(0, 20.0, 0, B), ( B =:= 8 -> S = 1 ; S = 0 ).

main :-
    set_random(seed(10268)),
    hill(0, H), f(H, VH),
    format("Hill Climbing from x=0 : x = ~w, f = ~w (stuck at local maximum)~n", [H, VH]),
    anneal(0, 20.0, 0, B), f(B, VB),
    format("Simulated Annealing    : best x = ~w, f = ~w~n", [B, VB]),
    findall(S, (between(1, 100, _), trial(S)), Ss), sum_list(Ss, N),
    format("Global maximum reached in ~w of 100 annealing runs~n", [N]).
