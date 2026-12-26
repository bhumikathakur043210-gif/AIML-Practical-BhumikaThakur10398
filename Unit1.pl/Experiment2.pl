% Experiment 2: Arithmetic Operations
% Factorial and Fibonacci using recursion

% Addition
add(X, Y, Z) :-
    Z is X + Y.

% Subtraction
subtract(X, Y, Z) :-
    Z is X - Y.

% Multiplication
multiply(X, Y, Z) :-
    Z is X * Y.

% Division
divide(X, Y, Z) :-
    Y =\= 0,
    Z is X / Y.

% Factorial calculation
factorial(0, 1).

factorial(N, F) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, F1),
    F is N * F1.

% Fibonacci series
fib(0, 0).
fib(1, 1).

fib(N, F) :-
    N > 1,
    N1 is N - 1,
    N2 is N - 2,
    fib(N1, F1),
    fib(N2, F2),
    F is F1 + F2.

% Query
?- add(10, 5, X).
X = 15.

?- factorial(5, X).
X = 120.

?- fib(6, X).
X = 8.
