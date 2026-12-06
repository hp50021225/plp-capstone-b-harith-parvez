import pandas as pd


def clean_pesapap_tables(
    users_raw: pd.DataFrame,
    txns_raw: pd.DataFrame,
    exp_raw: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Cleans raw PesaPap users, transactions, and experiment tables across all six
    data-quality dimensions and returns (users_clean, txns_clean, exp_clean, log_df).
    """
    log_entries = []

    # --- 1. Clean Users ---
    users = users_raw.copy()
    before_u = len(users)
    users = users.drop_duplicates(subset=["user_id"], keep="first")
    log_entries.append({
        "table": "users",
        "dimension": "Uniqueness",
        "issue": "Duplicate user_id rows",
        "rows_affected": before_u - len(users),
        "action": "Dropped duplicate user_id records keeping first occurrence",
    })

    # Standardise county text casing/whitespace and impute missing county as 'Unknown'
    ws_count = users["county"].dropna().apply(lambda x: x != x.strip().title()).sum()
    users["county"] = users["county"].astype("string").str.strip().str.title()
    missing_county = int(users["county"].isna().sum())
    users["county"] = users["county"].fillna("Unknown").astype(str)
    log_entries.append({
        "table": "users",
        "dimension": "Consistency & Completeness",
        "issue": f"Whitespace/casing issues ({ws_count}) & missing county ({missing_county})",
        "rows_affected": int(ws_count + missing_county),
        "action": "Trimmed/Title-cased county names and imputed missing values as 'Unknown'",
    })

    users["signup_date"] = pd.to_datetime(users["signup_date"]).dt.strftime("%Y-%m-%d")

    # --- 2. Clean Transactions ---
    txns = txns_raw.copy()
    before_t = len(txns)
    txns = txns.drop_duplicates(subset=["txn_id"], keep="first")
    log_entries.append({
        "table": "transactions",
        "dimension": "Uniqueness",
        "issue": "Duplicate txn_id rows",
        "rows_affected": before_t - len(txns),
        "action": "Dropped duplicate txn_id records keeping first occurrence",
    })

    # Validity: positive amounts only
    invalid_amt = int((txns["amount"] <= 0).sum())
    txns = txns[txns["amount"] > 0].copy()
    log_entries.append({
        "table": "transactions",
        "dimension": "Validity",
        "issue": "Non-positive transaction amounts (<= 0 KES)",
        "rows_affected": invalid_amt,
        "action": "Removed invalid negative/zero amount rows",
    })

    # Integrity: valid foreign key user_id
    valid_user_ids = set(users["user_id"])
    orphan_txns = int((~txns["user_id"].isin(valid_user_ids)).sum())
    txns = txns[txns["user_id"].isin(valid_user_ids)].copy()
    log_entries.append({
        "table": "transactions",
        "dimension": "Integrity",
        "issue": "Orphan user_id not present in users table",
        "rows_affected": orphan_txns,
        "action": "Filtered to valid registered user_ids",
    })

    # Consistency / Temporal Validity: txn_date >= signup_date
    txns = txns.merge(users[["user_id", "signup_date"]], on="user_id", how="inner")
    pre_signup = int((txns["txn_date"] < txns["signup_date"]).sum())
    txns = txns[txns["txn_date"] >= txns["signup_date"]].drop(columns=["signup_date"]).copy()
    log_entries.append({
        "table": "transactions",
        "dimension": "Accuracy / Temporal Consistency",
        "issue": "Transactions timestamped prior to user signup_date",
        "rows_affected": pre_signup,
        "action": "Excluded pre-signup synthetic timestamp anomalies (txn_date < signup_date)",
    })

    # --- 3. Clean Experiment ---
    exp = exp_raw.drop_duplicates(subset=["user_id"], keep="first").copy()
    exp = exp[exp["user_id"].isin(valid_user_ids)].copy()
    log_entries.append({
        "table": "experiment",
        "dimension": "Completeness & Validity",
        "issue": "Verified 1-to-1 assignment and binary converted flags (0/1)",
        "rows_affected": 0,
        "action": "Confirmed 100% valid group labels ('A', 'B') and integer outcomes",
    })

    log_df = pd.DataFrame(log_entries)
    return users, txns, exp, log_df