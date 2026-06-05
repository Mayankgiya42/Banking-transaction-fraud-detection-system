-- STORED PROCEDURES

-- 1. Daily Batch Fraud Detection
CREATE OR REPLACE PROCEDURE sp_daily_fraud_detection(p_date DATE)
LANGUAGE plpgsql AS $$
DECLARE
    txn RECORD;
BEGIN
    FOR txn IN 
        SELECT t.id, t.amount, EXTRACT(HOUR FROM t.transaction_date) as hr, m.risk_score
        FROM transactions t
        JOIN merchants m ON t.merchant_id = m.id
        WHERE DATE(t.transaction_date) = p_date
    LOOP
        -- Execute risk calculation logic via function
        DECLARE
            v_score INT := fn_calculate_risk_score(txn.amount, txn.hr::INT, txn.risk_score);
            v_cat VARCHAR;
        BEGIN
            IF v_score >= 30 THEN
                v_cat := fn_determine_risk_category(v_score);
                INSERT INTO fraud_alerts (transaction_id, risk_score, risk_category, status)
                VALUES (txn.id, v_score, v_cat, 'NEW')
                ON CONFLICT DO NOTHING;
            END IF;
        END;
    END LOOP;
END;
$$;

-- 2. Suspend High-Risk Accounts
CREATE OR REPLACE PROCEDURE sp_suspend_high_risk_accounts()
LANGUAGE plpgsql AS $$
BEGIN
    UPDATE accounts
    SET status = 'SUSPENDED'
    WHERE id IN (
        SELECT t.account_id
        FROM fraud_alerts f
        JOIN transactions t ON f.transaction_id = t.id
        WHERE f.risk_category = 'CRITICAL' AND f.status = 'NEW'
        GROUP BY t.account_id
        HAVING COUNT(f.id) >= 2
    );
END;
$$;

-- 3. Resolve Fraud Alert
CREATE OR REPLACE PROCEDURE sp_resolve_fraud_alert(
    p_alert_id INT, 
    p_status alert_status, 
    p_employee_id INT, 
    p_notes TEXT
) LANGUAGE plpgsql AS $$
BEGIN
    UPDATE fraud_alerts
    SET status = p_status,
        resolved_by = p_employee_id,
        resolution_notes = p_notes,
        updated_at = CURRENT_TIMESTAMP
    WHERE id = p_alert_id;
END;
$$;

-- 4. Update Merchant Risk Profile
CREATE OR REPLACE PROCEDURE sp_update_merchant_risk()
LANGUAGE plpgsql AS $$
BEGIN
    UPDATE merchants m
    SET risk_score = LEAST(100, risk_score + (
        SELECT COUNT(*) * 5 
        FROM transactions t 
        JOIN fraud_alerts f ON t.id = f.transaction_id 
        WHERE t.merchant_id = m.id AND f.risk_category IN ('HIGH', 'CRITICAL')
    ));
END;
$$;

-- 5. Generic Audit Log Generator
CREATE OR REPLACE PROCEDURE sp_generate_audit_log(
    p_table VARCHAR, p_action VARCHAR, 
    p_old JSONB, p_new JSONB
) LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO banking_audit.audit_logs (table_name, action, old_data, new_data)
    VALUES (p_table, p_action, p_old, p_new);
END;
$$;
