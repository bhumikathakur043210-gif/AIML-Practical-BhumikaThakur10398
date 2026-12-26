% Experiment 11: Map Coloring
% Constraint Satisfaction Problem using Backtracking

% Available colors
color(red).
color(green).
color(blue).

% Map coloring rules
map(WA, NT, SA, Q, NSW, V) :-

    % Assign colors to regions
    color(WA),
    color(NT),
    color(SA),
    color(Q),
    color(NSW),
    color(V),

    % Adjacent regions must have different colors
    WA \= NT,
    WA \= SA,
    NT \= SA,
    NT \= Q,
    SA \= Q,
    SA \= NSW,
    SA \= V,
    Q \= NSW,
    NSW \= V.

% Query
 ?- map(WA,NT,SA,Q,NSW,V).
 WA = red
NT = green
SA = blue
Q = red
NSW = green
V = red.
    
    
