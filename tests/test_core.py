
import pytest
from ai_launch_contract_clause.core import CLAUSES, ContractProfile, evaluate

ALL=tuple(CLAUSES)
def contract(**kw):
    base=dict(vendor="ExampleVendor (fictional)", clauses_present=ALL)
    base.update(kw); return ContractProfile(**base)

def test_full_contract_scores_100_approves():
    r=evaluate(contract()); assert r["score"]==100 and r["decision"]=="APPROVE" and r["grade"]=="A"
def test_vendor_trains_pauses_even_if_perfect():
    r=evaluate(contract(vendor_trains_on_data=True)); assert r["decision"]=="PAUSE"
    assert r["red_flags"][0]["severity"]=="critical"
def test_missing_no_training_is_critical_pause():
    r=evaluate(contract(clauses_present=tuple(c for c in ALL if c!="no_training")))
    assert r["decision"]=="PAUSE" and "no_training" in r["missing"]
def test_missing_ownership_flagged_high():
    r=evaluate(contract(clauses_present=tuple(c for c in ALL if c!="ownership")))
    assert any(f["clause"]=="ownership" and f["severity"]=="high" for f in r["red_flags"])
def test_missing_deletion_flagged():
    r=evaluate(contract(clauses_present=tuple(c for c in ALL if c!="deletion")))
    assert "deletion" in r["missing"] and r["score"]==85
def test_missing_indemnity_flagged():
    r=evaluate(contract(clauses_present=tuple(c for c in ALL if c!="indemnity")))
    assert "indemnity" in r["missing"]
def test_missing_audit_rights_medium():
    r=evaluate(contract(clauses_present=tuple(c for c in ALL if c!="audit_rights")))
    assert any(f["clause"]=="audit_rights" and f["severity"]=="medium" for f in r["red_flags"])
def test_missing_liability_cap_flagged():
    r=evaluate(contract(clauses_present=tuple(c for c in ALL if c!="liability_cap")))
    assert "liability_cap" in r["missing"]
def test_empty_contract_scores_zero_pauses():
    r=evaluate(contract(clauses_present=())); assert r["score"]==0 and r["decision"]=="PAUSE" and r["grade"]=="D"
def test_partial_contract_negotiates():
    keep=("no_training","ownership","deletion","indemnity")
    r=evaluate(contract(clauses_present=keep)); assert r["decision"]=="NEGOTIATE"
def test_slow_deletion_deducts_and_flags():
    r=evaluate(contract(deletion_days=180)); assert r["score"]==95
    assert any("Slow deletion" in f["label"] for f in r["red_flags"])
def test_cap_without_carveouts_deducts():
    r=evaluate(contract(cap_has_carveouts=False)); assert r["score"]==95
def test_low_cap_deducts():
    assert evaluate(contract(liability_cap_months=3))["score"]==95
def test_weights_sum_to_100():
    assert sum(w for _,w,_,_ in CLAUSES.values())==100
def test_recommendations_match_flags():
    r=evaluate(contract(clauses_present=("no_training",)))
    assert len(r["recommendations"])==len(r["red_flags"]) and r["recommendations"]
def test_present_sorted():
    r=evaluate(contract(clauses_present=("ownership","no_training")))
    assert r["present"]==["no_training","ownership"]
def test_unknown_clause_rejected():
    with pytest.raises(ValueError): contract(clauses_present=("magic",))
def test_empty_vendor_rejected():
    with pytest.raises(ValueError): contract(vendor=" ")
def test_negative_days_rejected():
    with pytest.raises(ValueError): contract(deletion_days=-1)
def test_grade_bands():
    keep=tuple(c for c in ALL if c not in ("audit_rights","subprocessor_notice"))
    assert evaluate(contract(clauses_present=keep))["grade"]=="B"
def test_disclaimer_present():
    assert "not legal advice" in evaluate(contract())["disclaimer"]
