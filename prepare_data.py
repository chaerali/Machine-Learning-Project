"""Validate locally available real-estate datasets and locate the optional combined data."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "CODES AND DATASETS"
required = (
    DATA / "airbnb.csv",
    DATA / "DATA BOOKING FINAL.csv",
)
missing = [str(path) for path in required if not path.is_file()]
if missing:
    print("Missing required source datasets:")
    print("\n".join(f"- {path}" for path in missing))
    raise SystemExit(1)

combined = DATA / "full_data.csv"
print("Verified source datasets:")
for path in required:
    print(f"- {path.name}")

if combined.is_file():
    print(f"Combined Booking dataset found: {combined.name}")
else:
    print("Combined Booking dataset not found: CODES AND DATASETS/full_data.csv")
    print("The notebook requires it. Re-run the Booking collection cells or add the original saved dataset; this script does not fabricate observations.")
