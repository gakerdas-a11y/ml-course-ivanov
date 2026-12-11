#!/usr/bin/env python
# Download the public Kaggle House Prices competition files from a public mirror.
# Verify the source and terms before redistribution; Kaggle's official source is preferred.
from pathlib import Path
import urllib.request

OUT = Path(__file__).resolve().parent
BASE = "https://raw.githubusercontent.com/Rswcf/houseprices_kaggle/master"
for filename in ("train.csv", "test.csv"):
    url = f"{BASE}/{filename}"
    target = OUT / filename
    print(f"Downloading {filename} ...")
    urllib.request.urlretrieve(url, target)
    print(f"Saved: {target} ({target.stat().st_size:,} bytes)")
