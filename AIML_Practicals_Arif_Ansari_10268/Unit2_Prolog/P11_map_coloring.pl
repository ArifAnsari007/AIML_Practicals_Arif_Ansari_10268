% Name: Arif Ansari | ERP:- 10268
% Practical 11: Map Colouring (Australia) as a CSP with backtracking
% Variables: regions. Domain: red, green, blue. Constraint: neighbours differ.
:- initialization(main, main).

colour(red). colour(green). colour(blue).
region(wa). region(nt). region(sa). region(q). region(nsw). region(v). region(t).

adj(wa,nt). adj(wa,sa). adj(nt,sa). adj(nt,q). adj(sa,q).
adj(sa,nsw). adj(sa,v). adj(q,nsw). adj(nsw,v).
neighbour(A, B) :- adj(A, B) ; adj(B, A).

solve([], S, S).
solve([R|Rs], Acc, S) :-
    colour(C),
    \+ (neighbour(R, N), memberchk(N-C, Acc)),
    solve(Rs, [R-C|Acc], S).

main :-
    findall(R, region(R), Rs), once(solve(Rs, [], S)), reverse(S, Sol),
    forall(member(R-C, Sol), format("~w = ~w~n", [R, C])).
