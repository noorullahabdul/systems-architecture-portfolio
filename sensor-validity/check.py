"""Check synthetic interface observations against SYS-14."""
import csv
import sys
from pathlib import Path

MAX_AGE_MS = 100

def main():
    failed = False
    report = csv.writer(sys.stdout, lineterminator="\n")
    report.writerow(["test", "case", "age_ms", "expected_valid", "observed_valid", "result"])
    with Path(__file__).with_name("trace.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError("No observations")
    for row in rows:
        age = int(row["now_ms"]) - int(row["sample_ms"])
        expected = int(0 <= age <= MAX_AGE_MS)
        observed = int(row["observed_valid"])
        mismatch = observed != expected
        failed |= mismatch
        report.writerow(["VAL-08", row["case"], age, expected, observed, "FAIL" if mismatch else "PASS"])
    return int(failed)

if __name__ == "__main__":
    sys.exit(main())
