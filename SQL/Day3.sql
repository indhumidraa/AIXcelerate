USE sqltraining;

-- DAY3
select empname,salary,
	max(salary) over() as highestsal
from employees
order by salary desc;

select e.empname,e.salary,d.deptname,
	max(e.salary) over(partition by e.deptid) as maxsal
from employees e
join departments d
on e.deptid = d.deptid
order by e.deptid,e.empid;

select empname,salary,
	row_number() over (order by salary desc, empid) as rownum,
    rank() over (order by salary desc) as salaryrank,
    dense_rank() over (order by salary desc) as denserank
from (
	select empid,empname,
		case
			when empid = 101 then 52000
            else salary
		end as salary
	from employees
) as sample
order by salary desc, empid;

select empname,deptid,salary,
	rank() over (partition by deptid order by salary desc) as deptrank
from employees
order by deptid,salary desc;

select empname,
	sum(salary) over () as totalsal,
    count(*) over (partition by deptid) as deptcount,
    min(salary) over () as minsal,
    max(salary) over () as maxsal
from employees
order by empid;

select empname,salary,
	sum(salary) over (
		order by empid
        rows between unbounded preceding and current row
	) as runningtotal
from employees
order by empid;

select empname,salary,
	sum(salary) over (
		order by empid
        rows between unbounded preceding and 2 following
	) as runningtotal
from employees
order by empid;

select empname, salary,
	lag(salary) over (order by empid) as prevsal,
    lead(salary) over (order by empid) as nxtsal
from employees
order by empid;

select empname,salary,
	first_value(salary) over (order by salary desc) as highestsal,
    last_value(salary) over (order by salary desc rows between unbounded preceding and unbounded following) as lowestsal
from employees
order by empid;

select empname,salary,
	ntile(3) over (order by salary desc, empid) as salgrp
from employees
order by salary desc, empid;

