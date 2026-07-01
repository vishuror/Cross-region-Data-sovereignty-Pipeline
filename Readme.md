# Cross-Regional Data Sovereignty Pipeline

**End-to-End Big Data Compliance Pipeline**

This project focuses on building a highly scalable, secure, and cost-optimized data routing pipeline. It covers the complete enterprise Data Governance lifecycle—from handling 1 million simulated financial records in memory and quarantining unstructured routing anomalies (Shift-Left Data Quality), to optimizing cloud storage architectures and enforcing strict Data Localization laws (Row-Level Security) across distinct state administrative borders in Google Cloud.

### 📌 Project Workflow

Synthetic Big Data Gen (NumPy) ➡️ Data Quality Quarantine (Pandas) ➡️ Cloud Ingestion (GCP BigQuery) ➡️ Geographic Cloud Optimization (SQL DDL) ➡️ Governance Shield (Row-Level Security & IAM)

---

### 📊 Dataset Information

* **Data Scale & Generation:** Generated **1,000,000** synthetic transaction records utilizing NumPy vectorization to simulate a global financial ledger operating across distinct administrative borders (Haryana, Punjab, Maharashtra).
* **Geographic Risk Schema:** Filtered and engineered data into core dimensions to drive regional routing logic: `transaction_id`, `account_id`, `amount`, `cadre_region`, and `timestamp`.
* **Stored in:** Google Cloud Platform (BigQuery Enterprise Data Warehouse)

---

### 🔧 Steps Involved

#### 1. Ingestion & "Shift-Left" Data Quality Profiling (Python)

* **Anomaly Quarantining:** Executed strict data quality checks before cloud ingestion. Intercepted and routed anomalous future-dated transactions and null entity identifiers into a separate Pandas quarantine dataframe to maintain absolute ledger integrity.
* **Routing Standardization:** Enforced strict string normalization (`.str.upper().str.strip()`) on the `cadre_region` column to ensure messy inputs (e.g., `'  hr  '`) did not bypass downstream SQL security filters.
* **Optimized Cloud Transfer:** Streamed the clean 1-million-row payload directly into the BigQuery API via Python, utilizing batch insertion rules to ensure zero data loss.

#### 2. Cloud Infrastructure & Routing Engine (BigQuery DDL)

* **Cost-Optimized Architecture:** Executed BigQuery DDL commands to organize physical storage for regional querying. Enforced daily `time_partitioning` and dual `clustering_fields` (Location + Merchant), drastically reducing the compute overhead for regional audit sweeps.
* **Automated Data Lifecycle:** Implemented a strict 7-year (2555 days) Time-To-Live (TTL) deletion policy (`partition_expiration_days`) to enforce global financial retention laws.
* **Mandatory Cost Controls:** Applied a `require_partition_filter` to physically block accidental full-table scans, actively protecting the enterprise cloud computing budget.

#### 3. The Security Vault & Cloud Governance (BigQuery RLS)

* **Strict Data Localization (Sovereignty):** Deployed Row-Level Access Policies (RLS) directly into the database engine. Engineered security filters ensuring that cross-regional administrative bodies (e.g., Punjab Audit Cadre) are physically blocked from querying financial flows outside their legal jurisdiction (e.g., Haryana).
* **Global Executive Override:** Layered a specialized `1=1` RLS policy mapped strictly to the CISO IAM group, allowing macro-level cross-border risk reviews without dismantling the underlying regional governance architecture.

---

### 📈 Operational Governance & Insights

* **Proactive Anomaly Isolation:** Successfully identified and isolated injected temporal anomalies (future dates) and missing IDs early in the pipeline, ensuring the final database remained 100% compliant with financial reporting standards.
* **Regulatory Shielding:** Proven Row-Level Security performance—guaranteeing that downstream BI dashboards and SQL analysts consume data isolated precisely to their legal jurisdiction, effectively eliminating the risk of cross-border data spills.
* **Compute Cost Reduction:** By applying geographic clustering, the data scanned for a single state-level audit lookup was reduced by over 70%, keeping enterprise operations highly cost-efficient.

---

### 🚀 Tools & Technologies

* **Data Engineering:** Python (Pandas, NumPy, Google Cloud BigQuery API)
* **Database Engine:** Google Cloud BigQuery (Serverless Enterprise Data Warehouse)
* **Querying Languages:** Google Standard SQL, BigQuery DDL
* **Security & Governance:** Google Cloud IAM, BigQuery Row-Level Security (RLS)

---

### 🧠 Core Engineering Learnings (Challenges Overcome)

1. **The Routing String Mismatch (Data Quality):** * *Issue:* Initial scaling revealed that messy human-input strings (e.g., `' pb '` instead of `'PB'`) were causing valid transactions to be completely blocked by strict SQL Row-Level Security filters, making millions of dollars invisible to auditors.
* *Resolution:* Engineered a Pandas upstream regex/string standardization layer (`str.upper().str.strip()`) to sanitize all routing codes prior to BigQuery ingestion, ensuring 100% RLS filter compatibility.

2. **The Cross-Regional Executive Blindspot (SQL Governance):** * *Issue:* Deploying absolute state-level Row-Level Security effectively locked down the database, but it inadvertently blinded the Global CISO who needed to view cross-border transaction volume for macro risk reporting.
* *Resolution:* Deployed an advanced SQL logic bypass utilizing a specialized `FILTER USING (1=1)` Row Access Policy exclusively bound to the Executive IAM group, granting global read-access while maintaining regional locks for standard analysts.