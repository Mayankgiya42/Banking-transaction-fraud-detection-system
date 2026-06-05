-- 1. Customer Account Summary View
CREATE OR REPLACE VIEW vw_customer_account_summary AS
SELECT 
    c.id AS customer_id, c.name AS customer_name,
    COUNT(a.id) AS total_accounts, SUM(a.balance) AS total_balance
FROM customers c
LEFT JOIN accounts a ON c.id = a.customer_id
GROUP BY c.id, c.name;

-- 2. Daily Transaction Stats
CREATE OR REPLACE VIEW vw_daily_transaction_stats AS
SELECT 
    DATE(transaction_date) AS txn_date,
    COUNT(*) AS total_txns,
    SUM(amount) AS total_volume,
    COUNT(CASE WHEN status = 'FAILED' THEN 1 END) AS failed_txns
FROM transactions
GROUP BY DATE(transaction_date);

-- 3. High Risk Transactions View
CREATE OR REPLACE VIEW vw_high_risk_transactions AS
SELECT 
    t.id AS transaction_id, t.amount, t.transaction_date,
    f.risk_score, f.risk_category, f.status AS alert_status,
    c.name AS customer_name
FROM transactions t
JOIN fraud_alerts f ON t.id = f.transaction_id
JOIN accounts a ON t.account_id = a.id
JOIN customers c ON a.customer_id = c.id
WHERE f.risk_category IN ('HIGH', 'CRITICAL');

-- 4. Merchant Fraud Stats
CREATE OR REPLACE VIEW vw_merchant_fraud_stats AS
SELECT 
    m.name AS merchant_name, m.category,
    COUNT(t.id) AS total_txns,
    COUNT(f.id) AS fraud_alerts_count,
    m.risk_score AS current_risk_profile
FROM merchants m
LEFT JOIN transactions t ON m.id = t.merchant_id
LEFT JOIN fraud_alerts f ON t.id = f.transaction_id
GROUP BY m.id, m.name, m.category, m.risk_score;

-- 5. Recent Audit Events
CREATE OR REPLACE VIEW vw_recent_audit_events AS
SELECT 
    id, table_name, action, changed_by, changed_at
FROM banking_audit.audit_logs
ORDER BY changed_at DESC LIMIT 500;
