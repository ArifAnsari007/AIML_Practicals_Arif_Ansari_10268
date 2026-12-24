% Name: Arif Ansari | ERP:- 10268
% Practical 1: Student-Course Knowledge Base
% Domains    : student, course (atoms; SWI-Prolog needs no declaration)
% Predicates : student/1, course/2, enrolled/2, classmates/3
% Clauses    : the facts and rules below.  Goals: see main/0.
:- initialization(main, main).

student(arif).  student(neha).  student(ravi).
course(ai, 'Intro to AI and ML').
course(dbms, 'Database Systems').
enrolled(arif, ai).  enrolled(arif, dbms).
enrolled(neha, ai).  enrolled(ravi, dbms).

classmates(A, B, C) :- enrolled(A, C), enrolled(B, C), A \== B.

main :-
    findall(C, enrolled(arif, C), Cs), format("Courses of arif: ~w~n", [Cs]),
    findall(S, enrolled(S, ai), Ss),   format("Students in AI: ~w~n", [Ss]),
    findall(S-C, classmates(arif, S, C), Ms), format("Classmates of arif: ~w~n", [Ms]).
