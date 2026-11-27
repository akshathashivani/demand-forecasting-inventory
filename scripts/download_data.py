"""Download M5 data into data/01_raw. Requires ~/.kaggle/kaggle.json and
accepting the competition rules on Kaggle once."""
import subprocess
import zipfile
from pathlib import Path

RAW = Path("data/01_raw")
RAW.mkdir(parents=True, exist_ok=True)

subprocess.run(
    ["kaggle", "competitions", "download", "-c", "m5-forecasting-accuracy", "-p", str(RAW)],
    check=True,
)
with zipfile.ZipFile(RAW / "m5-forecasting-accuracy.zip") as z:
    z.extractall(RAW)
print("Files:", sorted(p.name for p in RAW.iterdir()))
