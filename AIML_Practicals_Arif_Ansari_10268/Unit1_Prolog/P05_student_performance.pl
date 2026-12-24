% Name: Arif Ansari | ERP:- 10268
% Practical 5: Student Performance Analysis using rules
:- initialization(main, main).

marks(arif, 88).  marks(neha, 92).  marks(ravi, 56).
marks(pooja, 34). marks(aman, 75).

category(M, topper)  :- M >= 75.
category(M, average) :- M >= 40, M < 75.
category(M, fail)    :- M < 40.

main :-
    forall((marks(S, M), category(M, C)),
           format("~w : ~w marks -> ~w~n", [S, M, C])).
