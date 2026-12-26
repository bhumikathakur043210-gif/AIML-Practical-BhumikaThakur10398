% Experiment 9: Hill Climbing
% Numerical optimization problem

% Objective function
% Maximum value occurs at X = 5

value(X, F) :-
    F is 25 - (X-5)*(X-5).

% Generate left neighbor
candidate(X, N) :-
    N is X-1,
    N >= 0.

% Generate right neighbor
candidate(X, N) :-
    N is X+1,
    N =< 10.

% Find better neighbor
better_neighbor(X, Y) :-
    value(X, Current),
    findall(F-N,
        (candidate(X,N), value(N,F), F > Current),
        List),
    sort(List, Sorted),
    reverse(Sorted, [_-Y|_]).

% Stop when no better neighbor exists
hill_climb(X, X) :-
    \+ better_neighbor(X, _).

% Move towards better solution
hill_climb(X, Result) :-
    better_neighbor(X, Y),
    hill_climb(Y, Result).

% Start hill climbing
solve(Result) :-
    hill_climb(0, Result).


%Query
 ?- solve(X).
 X = 5.
