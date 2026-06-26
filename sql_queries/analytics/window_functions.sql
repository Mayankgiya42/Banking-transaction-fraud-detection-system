-- DEMONSTRATING ALL 7 REQUIRED WINDOW FUNCTIONS

-- 1. ROW_NUMBER(): Top 3 largest transactions per account
WITH ranked_transactions AS (
    SELECT
        account_id,
        amount,
        transaction_date,
        ROW_NUMBER() OVER (
            PARTITION BY account_id
            ORDER BY amount DESC
        ) AS rn
    FROM transactions
)
SELECT *
FROM ranked_transactions
WHERE rn <= 3;

-- 2 & 3. RANK() & DENSE_RANK(): Ranking branches by total customer count
SELECT b.name,
       COUNT(a.id) as num_accounts,
       RANK() OVER (ORDER BY COUNT(a.id) DESC) as rank,
       DENSE_RANK() OVER (ORDER BY COUNT(a.id) DESC) as dense_rank
FROM branches b
JOIN accounts a ON b.id = a.branch_id
GROUP BY b.id, b.name;

-- 4 & 5. LAG() & LEAD(): Find time difference between consecutive transactions
SELECT account_id, transaction_date, amount,
       LAG(transaction_date) OVER (PARTITION BY account_id ORDER BY transaction_date) as prev_txn_time,
       LEAD(transaction_date) OVER (PARTITION BY account_id ORDER BY transaction_date) as next_txn_time
FROM transactions;

-- 6 & 7. SUM() OVER & AVG() OVER: Running totals and moving averages
SELECT account_id, transaction_date, amount,
       SUM(amount) OVER (PARTITION BY account_id ORDER BY transaction_date) as cumulative_spend,
       AVG(amount) OVER (PARTITION BY account_id ORDER BY transaction_date ROWS BETWEEN 5 PRECEDING AND CURRENT ROW) as moving_avg_spend
FROM transactions;
