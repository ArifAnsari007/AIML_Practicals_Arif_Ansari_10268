% Name: Arif Ansari | ERP:- 10268
% Practical 3: Append, Reverse, Member search and Length
:- initialization(main, main).

my_append([], L, L).
my_append([H|T], L, [H|R]) :- my_append(T, L, R).

my_reverse(L, R) :- rev(L, [], R).
rev([], A, A).
rev([H|T], A, R) :- rev(T, [H|A], R).

my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

my_length([], 0).
my_length([_|T], N) :- my_length(T, M), N is M + 1.

main :-
    my_append([1,2,3], [4,5], A), format("Append : ~w~n", [A]),
    my_reverse(A, R),             format("Reverse: ~w~n", [R]),
    ( my_member(3, A) -> writeln('3 is a member') ; writeln('3 is not a member') ),
    my_length(A, N),              format("Length : ~w~n", [N]).
