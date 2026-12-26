% Experiment 12: N Queens Problem
% Solve using Backtracking

% Generate possible queen positions
queens(Qs) :-
    permutation([1,2,3,4], Qs),
    safe(Qs).

% Check all queen positions
safe([]).

safe([Q|Qs]) :-
    safe_from(Q, Qs, 1),
    safe(Qs).

% Check diagonal attacks
safe_from(_, [], _).

safe_from(Q, [Y|Ys], D) :-
    abs(Q-Y) =\= D,
    D1 is D+1,
    safe_from(Q, Ys, D1).

% Query
?- queens(Qs).
Qs = [2,4,1,3].