
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ai_launch_contract_clause.core import CLAUSES, ContractProfile, evaluate

contracts = [
    ContractProfile("ExampleVendor A (fictional)", tuple(CLAUSES)),
    ContractProfile("ExampleVendor B (fictional)",
                    ("no_training", "ownership", "security_commitments"),
                    deletion_days=180, liability_cap_months=3, cap_has_carveouts=False),
    ContractProfile("ExampleVendor C (fictional)", tuple(CLAUSES),
                    vendor_trains_on_data=True),
]
for c in contracts:
    r = evaluate(c)
    print(f"{r['vendor']}: score={r['score']} grade={r['grade']} decision={r['decision']}")
    print("  missing:", ", ".join(r["missing"]) or "none")
    for f in r["red_flags"]:
        print(f"  [{f['severity']}] {f['label']} -> {f['recommendation']}")
print("Teaching model only; not legal advice.")
