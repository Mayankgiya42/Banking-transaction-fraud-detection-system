-- QUERY OPTIMIZATION & INDEXING

-- 1. Standard B-Tree Indexes for Foreign Keys (Join performance)
CREATE INDEX IF NOT EXISTS idx_transactions_account_id ON transactions(account_id);
CREATE INDEX IF NOT EXISTS idx_transactions_merchant_id ON transactions(merchant_id);
CREATE INDEX IF NOT EXISTS idx_accounts_customer_id ON accounts(customer_id);

-- 2. Composite Index (Optimizing Time-Series Account queries)
CREATE INDEX IF NOT EXISTS idx_txn_account_date ON transactions(account_id, transaction_date DESC);

-- 3. Partial Index (Only index unresolved alerts - massive space saving)
CREATE INDEX IF NOT EXISTS idx_unresolved_alerts ON fraud_alerts(status) 
WHERE status IN ('NEW', 'INVESTIGATING');

-- 4. Partial Index (Only index failed transactions for quick reconciliation)
CREATE INDEX IF NOT EXISTS idx_failed_transactions ON transactions(status)
WHERE status = 'FAILED';

-- 5. Geospatial/Location mock index (Composite for rules)
CREATE INDEX IF NOT EXISTS idx_txn_location ON transactions(location_lat, location_lon);
