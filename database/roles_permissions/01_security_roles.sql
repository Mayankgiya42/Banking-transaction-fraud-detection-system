-- SECURITY AND PERMISSIONS

-- 1. Admin Role
CREATE ROLE banking_admin NOLOGIN;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO banking_admin;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA banking_audit TO banking_admin;

-- 2. Analyst Role (Read-Only on core, write on alerts)
CREATE ROLE banking_analyst NOLOGIN;
GRANT SELECT ON customers, accounts, transactions, branches, merchants TO banking_analyst;
GRANT SELECT, INSERT, UPDATE ON fraud_alerts TO banking_analyst;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA public TO banking_analyst;

-- 3. Auditor Role (Read-only on audit logs)
CREATE ROLE banking_auditor NOLOGIN;
GRANT SELECT ON ALL TABLES IN SCHEMA banking_audit TO banking_auditor;
GRANT SELECT ON fraud_alerts, transactions TO banking_auditor;

-- Example User Assignments (Mock)
-- CREATE USER john_doe WITH PASSWORD 'secure_pass';
-- GRANT banking_analyst TO john_doe;
