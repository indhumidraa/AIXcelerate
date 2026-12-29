USE sqltraining;

-- DAY1


CREATE TABLE Stu (
RollNo INT PRIMARY KEY, 
Name VARCHAR(50),
Age INT, 
Department VARCHAR(20),
Marks INT
);

INSERT INTO Stu (RollNo, Name, Age, Department, Marks) VALUES
(101,'Arun',18,'CSE',85),
(102,'Priya',19,'ECE',92),
(103,'Kavin',18,'IT',76),
(104,'Divya',20,'CSE',88),
(105,'Ravi',19,'ECE',92);

SELECT * FROM stu;

SELECT Name,Department FROM Stu;

SELECT * 
FROM Stu 
WHERE Age >18;

SELECT Name
FROM Stu
WHERE Department = 'ECE';

UPDATE Stu 
SET Age =19 
WHERE RollNo = 104;

delete from stu 
where RollNo = 105;

insert into stu 
values(105,'Ravi',19,'ECE',92);

SELECT name
from stu
order by age asc;

select distinct department
from stu;

select count(*)
from stu;

select * 
from stu
order by marks desc;

select department,count(*) 
from stu
group by department;

select avg(marks), max(marks), min(marks)
from stu;

SELECT department
FROM stu
GROUP BY department
HAVING COUNT(*) >= 2;

select name
from stu
order by marks desc,RollNo ASC
limit 2;

select name
from stu 
where age>=18 and department ='CSE';

select name 
from stu
where department = 'IT' or department = 'ECE';

select name
from stu 
where marks!=92;

select name 
from stu 
where name like '%i';

select name 
from stu
where department in ('IT','CSE','ECE');

select * ,
case 
when marks>=40 then 'Pass' 
else 'Fail'
end AS Result
from stu;


 