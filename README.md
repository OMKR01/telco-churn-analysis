# Telco Customer Churn Analysis & Retention Strategy

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)
![SQL](https://img.shields.io/badge/SQL-SQLite-lightgrey)
![scikit--learn](https://img.shields.io/badge/scikit--learn-ML%20Model-orange)

## Overview

An end to end data analysis project identifying why telecom customers churn and what actions could reduce it combining SQL based exploration, Python-based statistical analysis and machine learning, and an interactive Power BI dashboard for stakeholder-facing insights.

## Business Problem

Customer churn directly erodes recurring revenue, and acquiring a new customer typically costs far more than retaining an existing one. This project analyzes **7,043** telecom customers to answer:

- Which customer segments churn the most, and why?
- Can churn risk be predicted from customer profile and service data?
- What specific, targeted actions would most effectively reduce churn?

## Dataset

IBM Telco Customer Churn dataset (sourced via Kaggle) — **7,043** customer records with 33 attributes covering demographics, account information, services subscribed, billing, and churn status.

## Tools & Technologies

| Category                 | Tools                              |
| ------------------------ | ---------------------------------- |
| Data Cleaning & Analysis | Python (pandas, numpy)             |
| Querying                 | SQL (SQLite)                       |
| Visualization            | matplotlib, seaborn                |
| Machine Learning         | scikit-learn (Logistic Regression) |
| Dashboard                | Power BI                           |
| Environment              | Google Colab                       |

## Methodology

1. **Data Cleaning** — handled blank values in `Total Charges` (customers with 0 tenure), validated data types across 33 columns
2. **SQL Analysis** — queried churn rate by contract type via SQLite
3. **Exploratory Data Analysis** — visualized tenure distribution and monthly charges split by churn status
4. **Predictive Modeling** — trained a logistic regression model to predict churn risk and extract feature importance
5. **Dashboard Development** — built an interactive Power BI dashboard for stakeholder exploration

## Key Findings

**1. Overall churn rate: 26.54%** roughly 1 in 4 customers in this dataset have churned.

**2. Contract type is a major churn driver.**
Month to month customers churn at **42.71%**, compared to **11.27%** for one-year contracts and just **2.83%** for two year contracts a **~15x** difference between the least and most committed customers.

**3. Customers with dependents churn noticeably less.**
In the predictive model, "Dependents" was the single strongest individual predictor of retention (controlling for all other variables) customers with dependents are meaningfully less likely to churn than those without, suggesting family-tied customers are more stable and potentially warrant different retention treatment than single occupant accounts.

**4. Contract length remains a strong predictor even after controlling for other factors.**
Even alongside demographic and service variables in the full model, contract type remained a top-3 driver reinforcing that the SQL-level pattern isn't just a surface correlation.

**5. Paperless billing customers show a higher churn tendency** in the model, a secondary pattern worth flagging for further investigation rather than immediate action, it's a smaller effect than contract or dependents.

> **Note:** Revenue at risk, tenure bucket, internet service type, and payment-method breakdowns are planned additions see "Next Steps" below for the exact queries used to generate them.

## Model Performance

A logistic regression model was trained to predict customer churn:

- **Accuracy:** 81%
- **AUC Score:** 0.849
- **Precision (churn class):** 0.66
- **Recall (churn class):** 0.59
- **F1-score (churn class):** 0.62

**Top predictive features (by absolute coefficient magnitude):**
| Feature | Coefficient | Direction |
|---|---|---|
| Dependents | -1.613 | Reduces churn risk |
| Phone Service | -0.794 | Reduces churn risk |
| Contract | -0.784 | Longer contracts reduce churn risk |
| Paperless Billing | +0.362 | Increases churn risk |
| Partner | +0.317 | Increases churn risk |
| Online Security | -0.293 | Reduces churn risk |
| Tech Support | -0.256 | Reduces churn risk |

_(Coefficients from scikit-learn LogisticRegression, categorical variables encoded via LabelEncoder. Direction reflects the encoded category order, so interpretation for multi-category fields like Contract should be read alongside the raw SQL breakdown above rather than in isolation.)_

**Known limitation:** the solver reported a convergence warning (reached its iteration limit before fully converging). This doesn't invalidate the results, but a next iteration would increase `max_iter` or scale the numeric features worth mentioning proactively if asked about model rigor in an interview.

## Dashboard

### Overview

![Dashboard Overview](images/dashboard_overview.png)

### Churn by Segment

![Dashboard Segments](images/dashboard_segments.png)

### Exploratory Analysis

![Tenure and Charges Distribution](images/eda_tenure_charges.png)
![Churn Rate by Contract Type](images/churn_by_contract.png)

## Business Recommendations

1. **Prioritize retention incentives for month-to-month customers** — their 42.71% churn rate versus 2.83% for two-year contracts makes this segment the single highest leverage group for intervention.
2. **Investigate why paperless billing correlates with higher churn** — this could reflect a specific customer segment (e.g., more price-sensitive or digitally-only engaged customers) rather than the billing method itself; worth a follow-up segmentation before acting on it.
3. **Consider differentiated retention treatment for single-occupant accounts** (no dependents, no partner), since both show up as churn-increasing relative to family-tied accounts.
4. **Use the model's churn probability score to proactively flag at-risk customers**, rather than relying on complaints or cancellation requests as the first signal.

## Next Steps

A few breakdowns weren't computed in the current notebook and are natural follow-ups:

```sql
-- Revenue at risk
SELECT ROUND(SUM([Monthly Charges]), 2) AS monthly_revenue_at_risk
FROM customers WHERE [Churn Value] = 1;

-- Churn by payment method
SELECT [Payment Method], COUNT(*) AS total, SUM([Churn Value]) AS churned,
       ROUND(100.0 * SUM([Churn Value]) / COUNT(*), 2) AS churn_rate_pct
FROM customers GROUP BY [Payment Method] ORDER BY churn_rate_pct DESC;

-- Churn by internet service type
SELECT [Internet Service], COUNT(*) AS total, SUM([Churn Value]) AS churned,
       ROUND(100.0 * SUM([Churn Value]) / COUNT(*), 2) AS churn_rate_pct
FROM customers GROUP BY [Internet Service] ORDER BY churn_rate_pct DESC;
```

## Repository Structure

telco-churn-analysis/
├── README.md
├── requirements.txt
├── sql/churn_queries.sql
├── notebooks/telco_churn_colab.ipynb
├── images/
└── dashboard/telco_churn_dashboard.pbix, feature_importance.csv

## How to Run

1. Clone this repository
2. Open `notebooks/telco_churn_colab.ipynb` in Jupyter or Google Colab
3. Run cells sequentially to reproduce cleaning, EDA, and modeling
4. Open `dashboard/telco_churn_dashboard.pbix` in Power BI Desktop to explore the interactive dashboard

## Author

**OM KUMAR**

---

[linkedin.com/in/omkr03] • [omkr544@gmail.com] • [github.com/OMKR01]
