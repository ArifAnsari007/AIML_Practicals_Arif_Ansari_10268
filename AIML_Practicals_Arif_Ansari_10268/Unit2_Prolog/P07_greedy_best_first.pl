% Name: Arif Ansari | ERP:- 10268
% Practical 7: Greedy Best-First Search (expands the node with smallest h)
:- initialization(main, main).

edge(s,a,1). edge(s,b,4). edge(a,b,2). edge(a,c,5). edge(a,g,12).
edge(b,c,2). edge(c,g,3).
h(s,7). h(a,6). h(b,4). h(c,2). h(g,0).

greedy(Start, Goal, Path, Cost) :-
    h(Start, H), search([H-0-[Start]], Goal, [], Rev-Cost), reverse(Rev, Path).

search([_-C-[Goal|P]|_], Goal, _, [Goal|P]-C) :- !.
search([_-C-[N|P]|Open], Goal, Closed, Result) :-
    findall(H-C1-[M,N|P],
            ( edge(N, M, W), \+ memberchk(M, [N|Closed]), h(M, H), C1 is C + W ),
            Children),
    append(Children, Open, All),
    msort(All, Sorted),
    search(Sorted, Goal, [N|Closed], Result).


main :- greedy(s, g, P, C), format("Greedy path: ~w, cost = ~w~n", [P, C]).
