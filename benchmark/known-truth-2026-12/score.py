import json
cases=json.load(open("cases.json"))
print(f"{len(cases)} cases; pass-expected {sum(c['expected_gate']=='pass' for c in cases)}, fail-expected {sum(c['expected_gate']=='fail' for c in cases)}")
print("Baseline: method must recover KT-001, reject KT-002/KT-003 readings, keep KT-004 cribs fixed.")
