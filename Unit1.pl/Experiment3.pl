% Experiment 3: List Manipulation
% Append, Reverse, Member and Length

% Append two lists
append_list([], L, L).

append_list([H|T], L, [H|R]) :-
    append_list(T, L, R).

% Reverse a list
reverse_list([], []).

reverse_list([H|T], R) :-
    reverse_list(T, X),
    append_list(X, [H], R).

% Search an element
member_list(X, [X|_]).

member_list(X, [_|T]) :-
    member_list(X, T).

% Calculate list length
list_length([], 0).

list_length([_|T], N) :-
    list_length(T, N1),
    N is N1 + 1.

% Query
?- append_list([1,2], [3,4], X).
X = [1,2,3,4].

?- reverse_list([1,2,3], X).
X = [3,2,1].

?- member_list(2, [1,2,3]).
true.

?- list_length([1,2,3,4], X).
X = 4.