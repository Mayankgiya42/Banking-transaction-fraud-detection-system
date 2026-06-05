-- TRIGGERS

-- 1. Auto Fraud Check on Transaction Insert
CREATE OR REPLACE FUNCTION fn_trg_check_fraud() RETURNS TRIGGER AS $$
DECLARE
    v_score INT;
    v_cat VARCHAR;
BEGIN
    -- Only evaluate DEBIT completed transactions for real-time alerting
    IF NEW.type = 'DEBIT' THEN
        v_score := fn_calculate_risk_score(NEW.amount, EXTRACT(HOUR FROM NEW.transaction_date)::INT, 0);
        IF v_score >= 30 THEN
            v_cat := fn_determine_risk_category(v_score);
            INSERT INTO fraud_alerts (transaction_id, risk_score, risk_category)
            VALUES (NEW.id, v_score, v_cat);
        END IF;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_check_fraud
AFTER INSERT ON transactions
FOR EACH ROW EXECUTE FUNCTION fn_trg_check_fraud();

-- 2. Auto Account Balance Updater
CREATE OR REPLACE FUNCTION fn_trg_update_balance() RETURNS TRIGGER AS $$
BEGIN
    IF NEW.status = 'COMPLETED' THEN
        IF NEW.type = 'CREDIT' THEN
            UPDATE accounts SET balance = balance + NEW.amount WHERE id = NEW.account_id;
        ELSIF NEW.type = 'DEBIT' THEN
            UPDATE accounts SET balance = balance - NEW.amount WHERE id = NEW.account_id;
        END IF;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_update_account_balance
AFTER INSERT ON transactions
FOR EACH ROW EXECUTE FUNCTION fn_trg_update_balance();

-- 3. Prevent Negative Balance (Pre-check)
CREATE OR REPLACE FUNCTION fn_trg_prevent_negative() RETURNS TRIGGER AS $$
DECLARE
    v_curr_balance NUMERIC;
BEGIN
    IF NEW.type = 'DEBIT' THEN
        SELECT balance INTO v_curr_balance FROM accounts WHERE id = NEW.account_id;
        IF v_curr_balance < NEW.amount THEN
            NEW.status := 'FAILED'; -- Fail the transaction instead of rejecting entirely
        END IF;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_prevent_negative_balance
BEFORE INSERT ON transactions
FOR EACH ROW EXECUTE FUNCTION fn_trg_prevent_negative();

-- 4. Audit Accounts Table
CREATE OR REPLACE FUNCTION fn_trg_audit_accounts() RETURNS TRIGGER AS $$
BEGIN
    CALL sp_generate_audit_log('accounts', TG_OP, row_to_json(OLD)::jsonb, row_to_json(NEW)::jsonb);
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_audit_accounts
AFTER UPDATE OR DELETE ON accounts
FOR EACH ROW EXECUTE FUNCTION fn_trg_audit_accounts();

-- 5. Audit Customers Table
CREATE OR REPLACE FUNCTION fn_trg_audit_customers() RETURNS TRIGGER AS $$
BEGIN
    CALL sp_generate_audit_log('customers', TG_OP, row_to_json(OLD)::jsonb, row_to_json(NEW)::jsonb);
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_audit_customers
AFTER UPDATE OR DELETE ON customers
FOR EACH ROW EXECUTE FUNCTION fn_trg_audit_customers();
