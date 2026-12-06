-- ============================================================================
-- PesaPap Capstone Track B — Analytical SQL Queries (SQLite)
-- ============================================================================

-- Q1 (JOIN + Aggregation): Completed Total Payment Volume (TPV), transaction count, and active users by product
SELECT
    t.product,
    COUNT(t.txn_id) AS completed_txns,
    COUNT(DISTINCT t.user_id) AS active_users,
    ROUND(SUM(t.amount), 2) AS total_tpv_kes,
    ROUND(AVG(t.amount), 2) AS avg_txn_value_kes
FROM transactions t
JOIN users u ON t.user_id = u.user_id
WHERE t.status = 'Completed'
GROUP BY t.product
ORDER BY total_tpv_kes DESC;

-- Q2 (GROUP BY + HAVING): High-performing counties with > 600 active users and > KES 2,000,000 completed TPV
SELECT
    u.county,
    COUNT(DISTINCT u.user_id) AS registered_users,
    COUNT(DISTINCT t.user_id) AS active_users,
    ROUND(SUM(t.amount), 2) AS completed_tpv_kes
FROM users u
JOIN transactions t ON u.user_id = t.user_id
WHERE t.status = 'Completed' AND u.county != 'Unknown'
GROUP BY u.county
HAVING COUNT(DISTINCT t.user_id) > 600 AND SUM(t.amount) > 2000000
ORDER BY completed_tpv_kes DESC;

-- Q3 (LEFT JOIN + Window Function RANK): Rank acquisition channels by TPV and ARPU per active user
WITH channel_perf AS (
    SELECT
        u.acquisition_channel,
        COUNT(DISTINCT u.user_id) AS registered_users,
        COUNT(DISTINCT CASE WHEN t.status = 'Completed' THEN t.user_id END) AS active_users,
        ROUND(COALESCE(SUM(CASE WHEN t.status = 'Completed' THEN t.amount END), 0), 2) AS total_tpv_kes
    FROM users u
    LEFT JOIN transactions t ON u.user_id = t.user_id
    GROUP BY u.acquisition_channel
)
SELECT
    acquisition_channel,
    registered_users,
    active_users,
    ROUND(100.0 * active_users / registered_users, 1) AS activation_rate_pct,
    total_tpv_kes,
    ROUND(total_tpv_kes / NULLIF(active_users, 0), 2) AS arpu_kes,
    RANK() OVER (ORDER BY total_tpv_kes DESC) AS tpv_rank
FROM channel_perf
ORDER BY tpv_rank;

-- Q4 (CTE + Window Function LAG): Monthly Completed TPV, MAU, and Month-over-Month (MoM) TPV growth
WITH monthly_summary AS (
    SELECT
        strftime('%Y-%m', txn_date) AS txn_month,
        COUNT(DISTINCT user_id) AS mau,
        COUNT(txn_id) AS completed_txns,
        ROUND(SUM(amount), 2) AS monthly_tpv_kes
    FROM transactions
    WHERE status = 'Completed'
    GROUP BY txn_month
)
SELECT
    txn_month,
    mau,
    completed_txns,
    monthly_tpv_kes,
    LAG(monthly_tpv_kes) OVER (ORDER BY txn_month) AS prev_month_tpv_kes,
    ROUND(
        100.0 * (monthly_tpv_kes - LAG(monthly_tpv_kes) OVER (ORDER BY txn_month))
        / LAG(monthly_tpv_kes) OVER (ORDER BY txn_month),
        1
    ) AS mom_growth_pct
FROM monthly_summary
ORDER BY txn_month;

-- Q5 (JOIN + GROUP BY + HAVING): Identify high-value power users with >= 8 completed transactions and >= KES 15,000 TPV
SELECT
    u.user_id,
    u.county,
    u.acquisition_channel,
    u.kyc_tier,
    COUNT(t.txn_id) AS completed_txns,
    ROUND(SUM(t.amount), 2) AS total_tpv_kes
FROM users u
JOIN transactions t ON u.user_id = t.user_id
WHERE t.status = 'Completed'
GROUP BY u.user_id, u.county, u.acquisition_channel, u.kyc_tier
HAVING COUNT(t.txn_id) >= 8 AND SUM(t.amount) >= 15000
ORDER BY total_tpv_kes DESC
LIMIT 15;

-- Q6 (JOIN + CASE WHEN): Onboarding A/B experiment conversion rate by group and KYC tier
SELECT
    e.exp_group,
    u.kyc_tier,
    COUNT(e.user_id) AS assigned_users,
    SUM(e.converted) AS converted_users,
    ROUND(100.0 * AVG(e.converted), 2) AS conversion_rate_pct
FROM experiment e
JOIN users u ON e.user_id = u.user_id
GROUP BY e.exp_group, u.kyc_tier
ORDER BY u.kyc_tier, e.exp_group;