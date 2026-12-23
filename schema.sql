-- Reference Schema for Q4 & Q5 (Standard SQL / SQLite / PostgreSQL / MySQL)

CREATE TABLE departments (
    dept_id   INT PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL
);

CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    name   VARCHAR(50) NOT NULL,
    dept_id INT REFERENCES departments(dept_id),
    salary INT NOT NULL
);

INSERT INTO departments (dept_id, dept_name) VALUES
    (1, 'Engineering'),
    (2, 'Operations'),
    (3, 'Marketing');

INSERT INTO employees (emp_id, name, dept_id, salary) VALUES
    (1, 'Arun',    1, 90000),
    (2, 'Meera',   1, 75000),
    (3, 'Karthik', 1, 75000),
    (4, 'Divya',   2, 60000),
    (5, 'Rahul',   2, 65000);
