% Experiment 6: Breadth First Search
% Find shortest path in a graph

% Graph edges
edge(a, b).
edge(a, c).
edge(b, d).
edge(b, e).
edge(c, f).
edge(d, g).
edge(e, g).
edge(f, g).

% Treat graph as undirected
connected(X, Y) :-
    edge(X, Y).

connected(X, Y) :-
    edge(Y, X).

% BFS starting from a node
bfs([[Goal|Path]|_], Goal, Result) :-
    reverse([Goal|Path], Result).

bfs([[Node|Path]|Queue], Goal, Result) :-
    findall([Next,Node|Path],
        (connected(Node, Next),
         \+ member(Next, [Node|Path])),
        NewPaths),
    append(Queue, NewPaths, NewQueue),
    bfs(NewQueue, Goal, Result).

% Find shortest path
shortest_path(Start, Goal, Path) :-
    bfs([[Start]], Goal, Path).

% Query
?- shortest_path(a, g, X).

%Output:
X = [a, b, d, g].