% Name: Arif Ansari | ERP:- 10268
% Practical 8: A* Search, f(n) = g(n) + h(n)
:- initialization(main, main).

edge(s,a,1). edge(s,b,4). edge(a,b,2). edge(a,c,5). edge(a,g,12).
edge(b,c,2). edge(c,g,3).
h(s,7). h(a,6). h(b,4). h(c,2). h(g,0).     % admissible heuristic

astar(Start, Goal, Path, Cost) :-
    h(Start, H), search([H-0-[Start]], Goal, [], Rev-Cost), reverse(Rev, Path).

search([_-G-[Goal|P]|_], Goal, _, [Goal|P]-G) :- !.
search([_-G-[N|P]|Open], Goal, Closed, Result) :-
    (  memberchk(N, Closed)
    -> search(Open, Goal, Closed, Result)
    ;  findall(F-G1-[M,N|P],
               ( edge(N, M, W), \+ memberchk(M, Closed),
                 h(M, H), G1 is G + W, F is G1 + H ),
               Children),
       append(Children, Open, All),
       msort(All, Sorted),
       search(Sorted, Goal, [N|Closed], Result) ).

main :- astar(s, g, P, C), format("Optimal path: ~w, cost = ~w~n", [P, C]).
