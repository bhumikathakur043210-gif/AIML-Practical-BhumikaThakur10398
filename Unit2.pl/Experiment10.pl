% Experiment 10: Simulated Annealing
% Optimization using temperature

% Objective function
value(X, F) :-
    F is 25 - (X-5)*(X-5).

% Generate neighboring state
neighbor(X, Y) :-
    random_between(-1, 1, D),
    Y is X+D,
    Y >= 0,
    Y =< 10.

% Calculate difference in value
accept(X, Y, T) :-
    value(X, FX),
    value(Y, FY),
    Difference is FY-FX,
    ( Difference >= 0
    ;
      Probability is exp(Difference/T),
      random(R),
      R < Probability
    ).

% Simulated Annealing process
anneal(X, T, Result) :-
    ( T < 0.1 ->
        Result = X
    ;
        neighbor(X,Y),
        ( accept(X,Y,T) ->
            Next = Y
        ;
            Next = X
        ),
        NewT is T*0.9,
        anneal(Next,NewT,Result)
    ).

% Start optimization
solve(Result) :-
    set_random(seed(10)),
    anneal(0,10,Result).

%Query
 ?- solve(X).
 X = 5.
