% Experiment 5: Student Performance Analysis
% Rule-based classification using Prolog

% Student(Name, Mark1, Mark2, Mark3)
student(amit, 92, 88, 90).
student(neha, 75, 68, 72).
student(rahul, 45, 50, 48).
student(priya, 85, 78, 82).
student(rohit, 35, 55, 60).
student(sneha, 65, 58, 70).

% Calculate average marks
average(M1, M2, M3, Avg) :-
    Avg is (M1 + M2 + M3) / 3.

% Topper: Average >= 80 and every subject >= 60
topper(Name) :-
    student(Name, M1, M2, M3),
    average(M1, M2, M3, Avg),
    Avg >= 80,
    M1 >= 60,
    M2 >= 60,
    M3 >= 60.

% Average performer: Average 50 to below 80
% and every subject >= 40
average_performer(Name) :-
    student(Name, M1, M2, M3),
    average(M1, M2, M3, Avg),
    Avg >= 50,
    Avg < 80,
    M1 >= 40,
    M2 >= 40,
    M3 >= 40.

% Failed: Average below 50
failed(Name) :-
    student(Name, M1, M2, M3),
    average(M1, M2, M3, Avg),
    Avg < 50.

% Failed: Any subject mark below 40
failed(Name) :-
    student(Name, M1, M2, M3),
    (M1 < 40 ; M2 < 40 ; M3 < 40).

% Query
?- topper(amit).
true.

?- average_performer(neha).
true.

?- failed(rohit).
true.

 