# Write your MySQL query statement below
select Employee.name as Employee
from Employee
where Employee.salary > (select e.salary from Employee as e where e.id=Employee.managerId)