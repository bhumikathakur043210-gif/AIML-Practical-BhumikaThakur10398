% Experiment 7: Greedy Best First Search
% Search using heuristic function

% Graph edges
edge(a,b).
edge(a,c).
edge(b,d).
edge(b,e).
edge(c,f).
edge(d,g).
edge(e,g).
edge(f,g).

% Heuristic values
h(a,6).
h(b,4).
h(c,2).
h(d,3).
h(e,2).
h(f,1).
h(g,0).

% Greedy Best First Search
greedy(Start, Goal, Path) :-
    greedy_search([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

% Check whether goal is reached
greedy_search([[Goal|T]|_], Goal, [Goal|T]).

% Expand the node with lowest heuristic
greedy_search([[Node|T]|Rest], Goal, Path) :-
    findall(H-[Next,Node|T],
        (edge(Node,Next),
         \+ member(Next,[Node|T]),
         h(Next,H)),
        Children),
    append(Rest, Children, Open),
    keysort(Open, Sorted),
    pairs_values(Sorted, NewOpen),
    greedy_search(NewOpen, Goal, Path).


% Query
?- greedy(a,g,Path).
%output:
Path = [a,c,f,g].