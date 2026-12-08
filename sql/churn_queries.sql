-- Overall churn rate
SELECT ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS churn_rate_pct
FROM customers;

-- Churn rate by contract type
SELECT
  Contract,
  COUNT(*) AS total_customers,
  SUM(Churn) AS churned,
  ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY Contract
ORDER BY churn_rate_pct DESC;

-- Churn rate by tenure bucket
SELECT
  CASE
    WHEN tenure <= 12 THEN '0-1 yr'
    WHEN tenure <= 24 THEN '1-2 yr'
    WHEN tenure <= 48 THEN '2-4 yr'
    ELSE '4+ yr'
  END AS tenure_bucket,
  COUNT(*) AS total_customers,
  ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY tenure_bucket
ORDER BY churn_rate_pct DESC;

-- Revenue at risk from churned customers
SELECT ROUND(SUM(MonthlyCharges), 2) AS monthly_revenue_at_risk
FROM customers
WHERE Churn = 1;

-- Contract + tech support combo (key driver insight)
SELECT
  Contract,
  TechSupport,
  COUNT(*) AS total_customers,
  ROUND(100.0 * SUM(Churn) / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY Contract, TechSupport
ORDER BY churn_rate_pct DESC;