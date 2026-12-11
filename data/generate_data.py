import hashlib
import os
import numpy as np
import pandas as pd


def generate_pesapap_capstone_data(output_dir: str = "data", seed: int = 2026) -> None:
    os.makedirs(output_dir, exist_ok=True)
    rng = np.random.default_rng(seed)

    # 1. Users Table (6,000 rows)
    n_users = 6000
    raw_phones = [f"+2547{rng.integers(10000000, 99999999)}" for _ in range(n_users)]
    # Pseudonymise phone numbers using SHA-256 salted hash (Section 3.23 compliance)
    phone_hashes = [
        hashlib.sha256(f"pesapap_salt_{p}".encode("utf-8")).hexdigest()[:16]
        for p in raw_phones
    ]

    counties = rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
        n_users,
        p=[0.38, 0.22, 0.15, 0.15, 0.10],
    ).astype(object)
    # Inject realistic whitespace/case & missing values for cleaning audit
    counties[rng.choice(n_users, 45, replace=False)] = " nairobi "
    counties[rng.choice(n_users, 30, replace=False)] = None

    users = pd.DataFrame({
        "user_id": range(1, n_users + 1),
        "phone_hash": phone_hashes,
        "signup_date": (
            pd.to_datetime("2026-01-01")
            + pd.to_timedelta(rng.integers(0, 150, n_users), unit="D")
        ).strftime("%Y-%m-%d"),
        "county": counties,
        "acquisition_channel": rng.choice(
            ["Referral", "Social", "Agent", "Search"],
            n_users,
            p=[0.30, 0.28, 0.24, 0.18],
        ),
        "kyc_tier": rng.choice(["Basic", "Verified"], n_users, p=[0.45, 0.55]),
    })

    # Inject 25 duplicate user rows
    dup_users = users.iloc[rng.choice(n_users, 25, replace=False)]
    users = pd.concat([users, dup_users], ignore_index=True)

    # 2. Transactions Table (25,000 rows)
    n_txns = 25000
    txns = pd.DataFrame({
        "txn_id": range(10001, 10001 + n_txns),
        "user_id": rng.integers(1, n_users + 1, n_txns),
        "txn_date": (
            pd.to_datetime("2026-01-10")
            + pd.to_timedelta(rng.integers(0, 170, n_txns), unit="D")
        ).strftime("%Y-%m-%d"),
        "product": rng.choice(
            ["Send Money", "Airtime", "Bill Pay", "Merchant Pay"],
            n_txns,
            p=[0.36, 0.28, 0.21, 0.15],
        ),
        "amount": rng.lognormal(6.9, 0.85, n_txns).round(0),
        "status": rng.choice(["Completed", "Failed"], n_txns, p=[0.94, 0.06]),
    })

    # Inject negative/zero amount anomalies & 40 duplicate txn rows
    txns.loc[rng.choice(n_txns, 20, replace=False), "amount"] = -150.0
    dup_txns = txns.iloc[rng.choice(n_txns, 40, replace=False)]
    txns = pd.concat([txns, dup_txns], ignore_index=True)

    # 3. Onboarding Experiment Table (6,000 rows)
    exp = pd.DataFrame({
        "user_id": range(1, n_users + 1),
        "exp_group": rng.choice(["A", "B"], n_users),
    })
    is_b = exp["exp_group"] == "B"
    exp["converted"] = np.where(
        is_b, rng.random(n_users) < 0.145, rng.random(n_users) < 0.110
    ).astype(int)

    users.to_csv(os.path.join(output_dir, "users.csv"), index=False)
    txns.to_csv(os.path.join(output_dir, "transactions.csv"), index=False)
    exp.to_csv(os.path.join(output_dir, "experiment.csv"), index=False)
    print(f"Generated users ({len(users)}), transactions ({len(txns)}), and experiment ({len(exp)}) in '{output_dir}/'.")


if __name__ == "__main__":
    generate_pesapap_capstone_data()