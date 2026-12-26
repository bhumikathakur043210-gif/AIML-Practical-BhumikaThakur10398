% Experiment 8: A Star Search
% Find optimal path using path cost and heuristic

% Graph edges with costs
edge(a,b,2).
edge(a,c,4).
edge(b,d,3).
edge(b,e,5).
edge(c,f,2).
edge(d,g,2).
edge(e,g,3).
edge(f,g,3).

% Heuristic values
h(a,6).
h(b,4).
h(c,4).
h(d,2).
h(e,3).
h(f,2).
h(g,0).

% A Star Search
astar(Start, Goal, Path, Cost) :-
    h(Start,H),
    F is H,
    astar_search([F-[0,Start,[Start]]],
                 Goal, RevPath, Cost),
    reverse(RevPath,Path).

% Goal condition
astar_search([_-[Cost,Goal,Path]|_],
             Goal, Path, Cost).

% Expand current node
astar_search([_-[G,Node,Path]|Rest],
             Goal, Result, Cost) :-

    findall(F-[NewG,Next,[Next|Path]],
        (edge(Node,Next,C),
         \+ member(Next,Path),
         NewG is G+C,
         h(Next,H),
         F is NewG+H),
        Children),

    append(Rest,Children,Open),
    keysort(Open,Sorted),
    astar_search(Sorted,Goal,Result,Cost).


% Query
?- astar(a,g,Path,Cost).

%output:
Path = [a,b,d,g]
Cost = 7.