% Name: Arif Ansari | ERP:- 10268
% Practical 6: Breadth-First Search for the shortest path (fewest edges)
:- initialization(main, main).

edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,g). edge(e,f). edge(f,g).
connected(X, Y) :- edge(X, Y) ; edge(Y, X).

bfs(Start, Goal, Path) :- search([[Start]], Goal, [Start], R), reverse(R, Path).

% search(QueueOfReversedPaths, Goal, Visited, ReversedPath)
search([[Goal|P]|_], Goal, _, [Goal|P]) :- !.
search([[N|P]|Queue], Goal, Visited, Result) :-
    findall(M, (connected(N, M), \+ memberchk(M, Visited)), Found),
    sort(Found, New),
    findall([M,N|P], member(M, New), Paths),
    append(Queue, Paths, Queue1),
    append(Visited, New, Visited1),
    search(Queue1, Goal, Visited1, Result).

main :- bfs(a, g, P), length(P, Len), E is Len - 1,
        format("Shortest path: ~w (~w edges)~n", [P, E]).
