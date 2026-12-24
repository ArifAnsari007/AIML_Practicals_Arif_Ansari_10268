% Name: Arif Ansari | ERP:- 10268
% Practical 2: Arithmetic, Factorial and Fibonacci using recursion
:- initialization(main, main).

arithmetic(A, B) :-
    S is A + B, D is A - B, P is A * B,
    format("Sum=~w Difference=~w Product=~w~n", [S, D, P]),
    (  B =\= 0
    -> Q is A / B, M is A mod B, format("Quotient=~4f Modulus=~w~n", [Q, M])
    ;  writeln('Division by zero is not allowed') ).

factorial(0, 1).
factorial(N, F) :- N > 0, M is N - 1, factorial(M, G), F is N * G.

fib(N, F) :- fib(N, 0, 1, F).
fib(0, A, _, A) :- !.
fib(N, A, B, F) :- N > 0, M is N - 1, C is A + B, fib(M, B, C, F).

series(N, L) :- Last is N - 1, findall(F, (between(0, Last, I), fib(I, F)), L).

main :-
    arithmetic(17, 5),
    factorial(5, F), format("Factorial of 5 = ~w~n", [F]),
    series(10, L),   format("First 10 Fibonacci numbers: ~w~n", [L]).
