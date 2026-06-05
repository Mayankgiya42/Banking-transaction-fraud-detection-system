-- SQL-BASED FRAUD DETECTION RULES (Executed by App or Scheduler)

-- Rule 1: Transaction Amount > ₹100,000
SELECT * FROM transactions WHERE amount > 100000 AND type = 'DEBIT';

-- Rule 2: More than 5 transactions in 2 minutes (Velocity Check)
WITH TxnVelocity AS (
    SELECT id, account_id, transaction_date,
           COUNT(*) OVER (
               PARTITION BY account_id 
               ORDER BY transaction_date 
               RANGE BETWEEN INTERVAL '2 minutes' PRECEDING AND CURRENT ROW
           ) as recent_count
    FROM transactions
)
SELECT * FROM TxnVelocity WHERE recent_count > 5;

-- Rule 3: Multiple cities within short duration (e.g., 1 hour)
WITH CityChanges AS (
    SELECT id, account_id, city, transaction_date,
           LAG(city) OVER (PARTITION BY account_id ORDER BY transaction_date) as prev_city,
           LAG(transaction_date) OVER (PARTITION BY account_id ORDER BY transaction_date) as prev_time
    FROM transactions
)
SELECT * FROM CityChanges 
WHERE city != prev_city 
  AND EXTRACT(EPOCH FROM (transaction_date - prev_time))/3600 < 1;

-- Rule 4: Unusual account activity (> 3x average of last 30 days)
WITH AccountAverages AS (
    SELECT id, account_id, amount,
           AVG(amount) OVER (
               PARTITION BY account_id 
               ORDER BY transaction_date 
               RANGE BETWEEN INTERVAL '30 days' PRECEDING AND INTERVAL '1 day' PRECEDING
           ) as historical_avg
    FROM transactions
)
SELECT * FROM AccountAverages WHERE amount > (historical_avg * 3);

-- Rule 5: Night-time high-value transactions (Midnight to 5 AM, > ₹50,000)
SELECT * FROM transactions 
WHERE EXTRACT(HOUR FROM transaction_date) BETWEEN 0 AND 4 
  AND amount > 50000;
