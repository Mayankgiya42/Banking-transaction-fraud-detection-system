-- RECURSIVE CTE (Employee Manager Hierarchy)
WITH RECURSIVE employee_hierarchy AS (
    -- Anchor member
    SELECT id, name, role, manager_id, 1 AS level
    FROM employees
    WHERE manager_id IS NULL
    
    UNION ALL
    
    -- Recursive member
    SELECT e.id, e.name, e.role, e.manager_id, eh.level + 1
    FROM employees e
    INNER JOIN employee_hierarchy eh ON e.manager_id = eh.id
)
SELECT * FROM employee_hierarchy ORDER BY level, id;

-- DEMONSTRATING JOINS
-- INNER JOIN: Match accounts with customers
SELECT c.name, a.account_type FROM customers c INNER JOIN accounts a ON c.id = a.customer_id;

-- LEFT JOIN: Customers without accounts
SELECT c.name FROM customers c LEFT JOIN accounts a ON c.id = a.customer_id WHERE a.id IS NULL;

-- RIGHT JOIN: Branches without accounts
SELECT b.name FROM accounts a RIGHT JOIN branches b ON a.branch_id = b.id WHERE a.id IS NULL;

-- FULL JOIN: Compare active customers vs active accounts unconditionally
SELECT c.name, a.status FROM customers c FULL JOIN accounts a ON c.id = a.customer_id;

-- SELF JOIN: Employees and their Direct Managers
SELECT e1.name AS Employee, e2.name AS Manager
FROM employees e1
LEFT JOIN employees e2 ON e1.manager_id = e2.id;
