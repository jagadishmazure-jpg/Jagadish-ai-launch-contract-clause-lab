
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from ai_launch_contract_clause.core import CLAUSES, ContractProfile, evaluate

checks=[]
def check(n,c): checks.append((n,bool(c)))
full=evaluate(ContractProfile("ExampleVendor", tuple(CLAUSES)))
check("complete contract scores 100 and approves", full["score"]==100 and full["decision"]=="APPROVE")
trains=evaluate(ContractProfile("ExampleVendor", tuple(CLAUSES), vendor_trains_on_data=True))
check("vendor training on data pauses", trains["decision"]=="PAUSE")
missing=evaluate(ContractProfile("ExampleVendor", ("ownership",)))
check("missing no-training is a critical red flag",
      any(f["clause"]=="no_training" and f["severity"]=="critical" for f in missing["red_flags"]))
check("weak contract does not approve", missing["decision"]!="APPROVE")
check("weights sum to 100", sum(w for _,w,_,_ in CLAUSES.values())==100)
for n,ok in checks: print(("PASS" if ok else "FAIL"), n)
print("PASS" if all(ok for _,ok in checks) else "FAIL")
sys.exit(0 if all(ok for _,ok in checks) else 1)
