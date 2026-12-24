% Name: Arif Ansari | ERP:- 10268
% Practical 4: College Timetable Knowledge Base
:- initialization(main, main).

% class(Subject, Faculty, Room, Day, Time)
class(ai,      sharma, r101, monday,  '09:00').
class(dbms,    verma,  r102, monday,  '10:00').
class(os,      khan,   r101, tuesday, '09:00').
class(maths,   gupta,  r103, tuesday, '11:00').
class(ai_lab,  sharma, lab1, friday,  '14:00').

teaches(F, S)  :- class(S, F, _, _, _).
room_of(S, R)  :- class(S, _, R, _, _).
clash(S1, S2)  :- class(S1, _, R, D, T), class(S2, _, R, D, T), S1 @< S2.

main :-
    findall(S, teaches(sharma, S), L1), format("Subjects of Sharma: ~w~n", [L1]),
    room_of(dbms, R),                   format("Room for DBMS: ~w~n", [R]),
    findall(S-T, class(S,_,_,monday,T), L2), format("Monday classes: ~w~n", [L2]),
    findall(A-B, clash(A, B), L3),      format("Room clashes: ~w~n", [L3]).
