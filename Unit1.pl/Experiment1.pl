% Experiment 1: Student-Course Database
% Knowledge Base using Prolog

% Student facts
student(amit).
student(rahul).
student(neha).
student(priya).

% Course facts
course(python).
course(java).
course(ai).

% Enrollment facts
enrolled(amit, python).
enrolled(rahul, java).
enrolled(neha, ai).
enrolled(priya, python).

% Check student enrollment
enrolled_student(Name, Course) :-
    student(Name),
    course(Course),
    enrolled(Name, Course).

% Query
?- enrolled_student(amit, python).   

%output:
true.