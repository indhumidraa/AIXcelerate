use sqltraining;

-- DAY2


create table Employees(
EmpID INT PRIMARY KEY,
EmpName VARCHAR(10),
DeptID INT,
Salary INT,
ManagerID INT );

insert into Employees(EmpID,EmpName,DeptID,Salary,ManagerID)
values 
(101,'Arun',10,45000,NULL),
(102,'Priya',20,52000,101),
(103,'Kavin',10,38000,101),
(104,'Divya',30,60000,102),
(105,'Ravi',40,42000,101);

create table Departments(
DeptID INT,
DeptName VARCHAR(10) );

INSERT INTO Departments(DeptID,DeptName) 
values  
(10,'CSE'),
(20,'ECE'),
(30,'IT'),
(50,'Finance');

select E.empname, D.deptname 
from employees E
inner join departments D
on E.deptid = D.deptid;

select E.empname, D.deptname 
from employees E
left outer join departments D
on E.deptid = D.deptid;

select E.empname, D.deptname 
from employees E
right outer join departments D
on E.deptid = D.deptid;

select E.empname, D.deptname 
from employees E
left outer join departments D
on E.deptid = D.deptid
union
select E.empname, D.deptname 
from employees E
right outer join departments D
on E.deptid = D.deptid;

select e.empname, m.empname
from employees E
LEFT join employees M
on e.managerid = m.empid;

select deptid from employees
union 
select deptid from departments
order by deptid;

select deptid from employees
union all
select deptid from departments
order by deptid;

select empname,salary 
from employees
where salary > (
	select avg(salary)
    from employees
);

select empname 
from employees
where deptid in (
	select deptid 
    from departments
);

select empname as Highest
from employee
where salary = (
	select max(salary) 
    from employees
);

select * from departments;
 
select * from employees;


