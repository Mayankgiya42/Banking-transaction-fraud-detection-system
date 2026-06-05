-- QUERY OPTIMIZATION DEMO

-- SCENARIO: Finding large volumes of failed transactions within a date range.

-- BEFORE OPTIMIZATION (Requires full table scan or slow index scan)
EXPLAIN ANALYZE 
SELECT * FROM transactions 
WHERE status = 'FAILED' 
  AND transaction_date >= '2025-01-01';

/*
Execution Plan Output (Simulated without index):
Seq Scan on transactions  (cost=0.00..3421.00 rows=1500 width=128) (actual time=0.05..14.20)
Filter: ((status = 'FAILED'::transaction_status) AND (transaction_date >= '2025-01-01 00:00:00'))
Rows Removed by Filter: 98500
*/

-- CREATING PARTIAL INDEX (Already in 01_indexes.sql)
-- CREATE INDEX idx_failed_transactions ON transactions(status, transaction_date) WHERE status = 'FAILED';

-- AFTER OPTIMIZATION (Uses highly selective partial index)
EXPLAIN ANALYZE 
SELECT * FROM transactions 
WHERE status = 'FAILED' 
  AND transaction_date >= '2025-01-01';

/*
Execution Plan Output (Simulated with partial index):
Bitmap Heap Scan on transactions  (cost=14.2..112.5 rows=1500 width=128) (actual time=0.01..0.85)
Recheck Cond: (status = 'FAILED'::transaction_status AND transaction_date >= '2025-01-01 00:00:00')
  -> Bitmap Index Scan on idx_failed_transactions
*/
