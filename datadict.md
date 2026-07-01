# Data Dictionary: Cross-Regional Data Sovereignty Pipeline

This document tracks the schema, data quality rules, and security policies for the Cross-Regional Data Sovereignty pipeline. Quarantined anomalous operational data (future-dated ledgers and null routing IDs) are filtered from the raw payload to enforce Data Quality upstream. The remaining columns are classified below to ensure strict geographic isolation via Row-Level Security before regional audit teams touch it.
Important step before anything......

# Governance Security Tiers:

1. PUBLIC: General operational data. No access restrictions.
2. INTERNAL: Business-sensitive financial data. Available only to authenticated risk teams within their specific geographic jurisdiction.
3. RESTRICTED_PII: Highly sensitive identifiers. Quarantined at the base-table level and strictly regulated via Identity and Access Management (IAM).

---

---

# BASE TABLE: central_ledger_transactions

```text
Access Control: Full global SELECT access REVOKED for standard roles. Restricted entirely via Row-Level Access Policies (RLS) tied to administrative cadres. DB Admins only.

Columns:

    transaction_id (String) -> INTERNAL: Unique ledger execution key. Nulls quarantined upstream.

    account_id (Integer) -> RESTRICTED_PII: High-cardinality unique client checking identifier.

    amount (Float) -> INTERNAL: Transaction value, normalized to Base Currency (INR).

    cadre_region (String) -> INTERNAL: Critical Routing Attribute. Target for geographic Row-Level Security policies and table clustering.

    timestamp (Timestamp) -> PUBLIC: Execution time. Mandatory partition filter key.


  | Source Column | Target DB Column | Data Type | Governance Tier | Business Definition |
| --- ----------| ---------------- | --------- | --------------- | ------------------- |
| transaction_id | transaction_id | STRING | Internal | Unique alphanumeric transaction execution key. |
| account_id | account_id | INT64 | RESTRICTED_PII | Unique numerical client account identifier. |
| amount | amount | FLOAT64 | Internal | Validated transfer amount (Normalized to INR). |
| cadre_region | cadre_region | STRING | Internal | Administrative State Code (e.g., DL, HR, MH) for geographic RLS routing. |
| timestamp | timestamp | TIMESTAMP | Public | System event execution time. Used for daily cloud partitioning. |


# SECURE CONSUMPTION LAYER: Row-Level Access Policies (RLS)
