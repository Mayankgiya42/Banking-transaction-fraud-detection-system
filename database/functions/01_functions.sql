-- ADVANCED POSTGRESQL FUNCTIONS

-- 1. Calculate base risk score for a transaction
CREATE OR REPLACE FUNCTION fn_calculate_risk_score(
    p_amount NUMERIC,
    p_hour INT,
    p_merchant_risk NUMERIC
) RETURNS INT AS $$
DECLARE
    v_score INT := 0;
BEGIN
    -- Rule 1: High Amount (> 100,000 = 40 pts, > 50,000 = 20 pts)
    IF p_amount > 100000 THEN v_score := v_score + 40;
    ELSIF p_amount > 50000 THEN v_score := v_score + 20;
    END IF;

    -- Rule 2: Night Transaction (Midnight to 5 AM)
    IF p_hour >= 0 AND p_hour <= 5 THEN
        v_score := v_score + 20;
    END IF;

    -- Rule 3: Merchant Risk Inclusion
    IF p_merchant_risk > 80 THEN
        v_score := v_score + 25;
    END IF;

    RETURN v_score;
END;
$$ LANGUAGE plpgsql;

-- 2. Determine Risk Category based on score
CREATE OR REPLACE FUNCTION fn_determine_risk_category(p_score INT) 
RETURNS VARCHAR AS $$
BEGIN
    IF p_score >= 80 THEN RETURN 'CRITICAL';
    ELSIF p_score >= 60 THEN RETURN 'HIGH';
    ELSIF p_score >= 30 THEN RETURN 'MEDIUM';
    ELSE RETURN 'LOW';
    END IF;
END;
$$ LANGUAGE plpgsql;

-- 3. Haversine Distance (Mock geospatial calculation for Multi-City rules)
CREATE OR REPLACE FUNCTION fn_haversine_distance(
    lat1 NUMERIC, lon1 NUMERIC, 
    lat2 NUMERIC, lon2 NUMERIC
) RETURNS NUMERIC AS $$
DECLARE
    x NUMERIC;
    y NUMERIC;
BEGIN
    -- Rough approximation for demo purposes (Pythagorean on lat/lon)
    -- In production, PostGIS ST_Distance would be used.
    x := (lon2 - lon1) * cos((lat1 + lat2) / 2.0 * pi() / 180.0);
    y := (lat2 - lat1);
    RETURN sqrt(x * x + y * y) * 111.319; -- Rough km distance
END;
$$ LANGUAGE plpgsql IMMUTABLE;

-- 4. Get Account Daily Total
CREATE OR REPLACE FUNCTION fn_get_account_daily_total(p_account_id INT, p_date DATE)
RETURNS NUMERIC AS $$
DECLARE
    v_total NUMERIC;
BEGIN
    SELECT COALESCE(SUM(amount), 0) INTO v_total
    FROM transactions
    WHERE account_id = p_account_id
      AND DATE(transaction_date) = p_date
      AND type = 'DEBIT' AND status = 'COMPLETED';
    RETURN v_total;
END;
$$ LANGUAGE plpgsql STABLE;

-- 5. Is Suspicious Merchant (Boolean check)
CREATE OR REPLACE FUNCTION fn_is_suspicious_merchant(p_merchant_id INT)
RETURNS BOOLEAN AS $$
DECLARE
    v_risk NUMERIC;
BEGIN
    SELECT risk_score INTO v_risk FROM merchants WHERE id = p_merchant_id;
    RETURN COALESCE(v_risk, 0) > 85;
END;
$$ LANGUAGE plpgsql STABLE;
