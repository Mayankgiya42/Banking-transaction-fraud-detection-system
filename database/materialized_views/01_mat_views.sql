-- MATERIALIZED VIEWS (For heavy reporting, refreshed periodically)

-- 1. Monthly Branch Performance
CREATE MATERIALIZED VIEW mv_monthly_branch_performance AS
SELECT 
    b.name AS branch_name,
    DATE_TRUNC('month', t.transaction_date) AS month,
    COUNT(t.id) AS total_transactions,
    SUM(t.amount) AS total_volume
FROM branches b
JOIN accounts a ON b.id = a.branch_id
JOIN transactions t ON a.id = t.account_id
GROUP BY b.name, DATE_TRUNC('month', t.transaction_date)
WITH DATA;

-- 2. Fraud Trends By Category
CREATE MATERIALIZED VIEW mv_fraud_trends_by_category AS
SELECT 
    DATE(t.transaction_date) AS alert_date,
    f.risk_category,
    COUNT(*) AS alert_count
FROM fraud_alerts f
JOIN transactions t ON f.transaction_id = t.id
GROUP BY DATE(t.transaction_date), f.risk_category
WITH DATA;

-- 3. Customer Risk Profile Aggregation
CREATE MATERIALIZED VIEW mv_customer_risk_profile AS
SELECT 
    c.id, c.name,
    COUNT(f.id) AS historical_alerts,
    MAX(f.risk_score) AS max_risk_score,
    SUM(t.amount) AS total_fraud_amount
FROM customers c
JOIN accounts a ON c.id = a.customer_id
JOIN transactions t ON a.id = t.account_id
LEFT JOIN fraud_alerts f ON t.id = f.transaction_id
GROUP BY c.id, c.name
WITH DATA;
