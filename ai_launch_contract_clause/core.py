
"""Contract-clause scoring for a fictional AI vendor agreement.

Teaching model only: it scores supplied fictional clause flags, flags missing
protections, and pauses when the vendor trains on customer data. It is not
legal advice and reviews no real contract.
"""
from dataclasses import dataclass

# clause key -> (label, weight, severity when missing, recommendation)
CLAUSES = {
    "no_training": ("No training on customer data", 20, "critical",
                    "Add an explicit ban on training/fine-tuning on customer data"),
    "ownership": ("Customer owns inputs and outputs", 15, "high",
                  "State customer ownership of inputs, outputs, and derived data"),
    "deletion": ("Deletion/return on termination", 15, "high",
                 "Require return and certified deletion within a fixed window"),
    "indemnity": ("IP and privacy indemnity", 15, "high",
                  "Require indemnity for IP infringement and privacy breaches"),
    "liability_cap": ("Liability cap with carve-outs", 10, "medium",
                      "Set a cap with carve-outs for IP, privacy, and confidentiality"),
    "audit_rights": ("Audit / assurance rights", 10, "medium",
                     "Add audit rights or current assurance reports on request"),
    "subprocessor_notice": ("Subprocessor change notice", 5, "medium",
                            "Require advance notice and objection rights for subprocessors"),
    "security_commitments": ("Security commitments", 10, "high",
                             "Commit to named controls, encryption, and breach notice timing"),
}

@dataclass(frozen=True)
class ContractProfile:
    vendor: str
    clauses_present: tuple = ()
    vendor_trains_on_data: bool = False
    deletion_days: int = 30
    liability_cap_months: int = 12
    cap_has_carveouts: bool = True

    def __post_init__(self):
        if not self.vendor.strip():
            raise ValueError("vendor must not be empty")
        unknown = set(self.clauses_present) - set(CLAUSES)
        if unknown:
            raise ValueError(f"unknown clauses: {sorted(unknown)}")
        if self.deletion_days < 0 or self.liability_cap_months < 0:
            raise ValueError("days/months must not be negative")

def evaluate(contract):
    present = set(contract.clauses_present)
    score, missing, flags = 0, [], []
    for key, (label, weight, severity, rec) in CLAUSES.items():
        if key in present:
            score += weight
        else:
            missing.append(key)
            flags.append({"clause": key, "label": label, "severity": severity,
                          "recommendation": rec})
    # Quality adjustments on clauses that are present but weak.
    if "deletion" in present and contract.deletion_days > 90:
        flags.append({"clause": "deletion", "label": "Slow deletion window",
                      "severity": "medium",
                      "recommendation": f"Deletion in {contract.deletion_days}d is slow; push for 30 days or less"})
        score -= 5
    if "liability_cap" in present and not contract.cap_has_carveouts:
        flags.append({"clause": "liability_cap", "label": "Cap without carve-outs",
                      "severity": "high",
                      "recommendation": "Carve IP, privacy, and confidentiality out of the cap"})
        score -= 5
    if "liability_cap" in present and contract.liability_cap_months < 12:
        flags.append({"clause": "liability_cap", "label": "Low liability cap",
                      "severity": "medium",
                      "recommendation": "Cap under 12 months of fees is thin for AI risk"})
        score -= 5
    score = max(0, min(100, score))
    pause = contract.vendor_trains_on_data
    if pause:
        flags.insert(0, {"clause": "no_training", "label": "Vendor trains on customer data",
                         "severity": "critical",
                         "recommendation": "PAUSE: do not sign or send data until training use is contractually excluded"})
    critical = [f for f in flags if f["severity"] == "critical"]
    if pause or critical:
        decision = "PAUSE"
    elif score >= 85 and not [f for f in flags if f["severity"] == "high"]:
        decision = "APPROVE"
    elif score >= 55:
        decision = "NEGOTIATE"
    else:
        decision = "PAUSE"
    grade = "A" if score >= 90 else "B" if score >= 75 else "C" if score >= 55 else "D"
    return {"vendor": contract.vendor, "score": score, "grade": grade,
            "decision": decision, "present": sorted(present), "missing": missing,
            "red_flags": flags,
            "recommendations": [f["recommendation"] for f in flags],
            "disclaimer": "Teaching model only; not legal advice."}
