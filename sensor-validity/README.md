# Sensor validity at the timeout boundary

An independent system architecture example by Noorullah Abdul Khadar. All input values and observations are synthetic. No vehicle, supplier or product test results are included.

## Interface and requirement

SYS-14 specifies that a sample older than 100 ms is stale. Exactly 100 ms remains valid in this example. SW-27 maps the result to a Boolean validity flag. VAL-08 compares that flag with the requirement at the consuming interface. Time values are integer milliseconds on one monotonic clock. A newly received sample restores validity immediately. A future timestamp is invalid. Missing frames before startup, clock wrap and recovery filtering would need separate requirements.

## Reproduce

Run `python3 check.py` with Python 3.9 or newer from this directory. The program reads trace.csv and prints the report stored in expected.csv. Exit code 1 indicates a mismatch. Change the observed flag at 100 ms to 0 in a copy of trace.csv and rerun to check failure detection.

## Change assessment

If a supplier changes the update period, review the permissible age with the product owner. Record the approved requirement revision, repeat the boundary tests on the target build and link the captured log to the release decision. The synthetic example only demonstrates the checker.
