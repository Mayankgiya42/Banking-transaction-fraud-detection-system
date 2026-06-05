-- SINGLE-ROW: Find transactions larger than the global average
SELECT * FROM transactions 
WHERE amount > (SELECT AVG(amount) FROM transactions);

-- MULTI-ROW: Find customers who have suspended accounts
SELECT * FROM customers 
WHERE id IN (SELECT customer_id FROM accounts WHERE status = 'SUSPENDED');

-- CORRELATED: Find transactions that are larger than the average for that specific account
SELECT t1.id, t1.account_id, t1.amount
FROM transactions t1
WHERE t1.amount > (
    SELECT AVG(amount) 
    FROM transactions t2 
    WHERE t2.account_id = t1.account_id
);
