#!/usr/bin/env python
# Download the public IBM Telco Customer Churn sample dataset.
from pathlib import Path
import urllib.request

out = Path(__file__).resolve().parent / "telco_churn.csv"
url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
print("Downloading Telco Customer Churn...")
urllib.request.urlretrieve(url, out)
print(f"Saved {out} ({out.stat().st_size:,} bytes)")
