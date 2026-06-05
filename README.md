# Banking Transaction Fraud Detection System

## 📌 Project Overview
A production-grade, highly scalable Banking Transaction Fraud Detection System built primarily using advanced **PostgreSQL** and **Python**. It features a comprehensive data architecture, automated risk scoring, real-time trigger-based evaluations, and an interactive **Streamlit** dashboard for analysts.

This system evaluates high-frequency transaction data to detect anomalous patterns (e.g., night-time high-value transfers, sudden multi-city transactions, and velocity limit breaches) and automatically flags accounts using configurable fraud rules.

## 🏗 Architecture
1. **Data Layer**: PostgreSQL (Core engine for processing, joins, window functions, and procedures).
2. **Data Engineering Layer**: Python & Pandas for automated data generation, ELT processing, and bulk loading.
3. **Analytics Layer**: Advanced SQL Analytics (CTEs, recursive queries, materialized views).
4. **Presentation Layer**: Streamlit multi-page dashboard for interactive investigation.

## 🗂 Folder Structure
```text
Banking-Transaction-Fraud-Detection-System/
├── data/                    # Generated mock datasets
├── database/                # DDL, schema, functions, triggers, audit
├── sql_queries/             # Advanced SQL analytics, fraud rules, optimization
├── python/                  # Data generators and loaders
├── streamlit_app/           # Interactive Python dashboard
├── docs/                    # Additional documentation
├── screenshots/             # UI Previews
├── README.md                # Project documentation
├── requirements.txt         # Python dependencies
└── tech_stack_used.md       # Detailed breakdown of technologies
```

## 📊 Database Design (ER Diagram)
```text
[customers] 1 ----- M [accounts]
[branches] 1 ------ M [accounts]
[branches] 1 ------ M [employees] (Self-referencing for managers)
[accounts] 1 ------ M [transactions]
[merchants] 1 ----- M [transactions]
[transactions] 1 -- 1 [fraud_alerts]
[fraud_rules] 1 --- M [fraud_alerts]
```
**Normalization**: The database is normalized up to 3NF to ensure data integrity, reduce redundancy, and isolate domain boundaries (e.g., separating merchants from branches and customers from accounts).

## 🚀 Setup Instructions
1. Clone the repository.
2. Install Python dependencies: `pip install -r requirements.txt`
3. Start a PostgreSQL instance.
4. Run the data generator: `python python/data_generator/generate_data.py`
5. Execute the SQL scripts in `database/tables/` followed by functions, procedures, and triggers.
6. Launch the dashboard: `streamlit run streamlit_app/dashboard.py`

## 🧠 SQL Concepts Demonstrated
- **Basic SQL**: Filtering, aggregation, group by.
- **Joins**: INNER, LEFT, RIGHT, FULL, and SELF joins.
- **Subqueries**: Single-row, multi-row, and correlated subqueries.
- **CTEs**: Standard and Recursive CTEs (Employee hierarchies).
- **Window Functions**: ROW_NUMBER, RANK, DENSE_RANK, LAG, LEAD, SUM OVER, AVG OVER.
- **Optimization**: Partial indexes, composite indexes, execution plan analysis.
- **Advanced Postgres**: Triggers, Stored Procedures, Functions, Materialized Views.

## 💼 Business Impact
- **Reduced False Positives**: Granular point-based risk scoring reduces manual review load.
- **Automated Audit**: 100% compliance tracking on sensitive data changes.
- **Real-time Alerting**: Immediate detection of anomalies saves potential financial loss.
