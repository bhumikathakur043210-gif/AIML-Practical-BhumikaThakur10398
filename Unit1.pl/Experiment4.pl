% Experiment 4: College Timetable Database
% Store faculty, subjects and classrooms

% Timetable facts
timetable(monday, python, amit, room101).
timetable(tuesday, java, rahul, room102).
timetable(wednesday, ai, neha, room103).
timetable(thursday, maths, priya, room104).
timetable(friday, dbms, rohit, room105).

% Find subject on a particular day
subject(Day, Subject) :-
    timetable(Day, Subject, _, _).

% Find faculty for a subject
faculty(Subject, Teacher) :-
    timetable(_, Subject, Teacher, _).

% Find classroom for a subject
classroom(Subject, Room) :-
    timetable(_, Subject, _, Room).

% Query
?- subject(monday, X).
X = python.

?- faculty(java, X).
X = rahul.

?- classroom(ai, X).
X = room103.