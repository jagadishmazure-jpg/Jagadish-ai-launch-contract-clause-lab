# Jagadish-ai-launch-contract-clause-lab

By Aventure Cloud

## Is this AI vendor contract safe to sign?

A fictional, offline teaching model that scores a vendor agreement against
eight launch-critical clauses: no training on customer data, ownership of
inputs/outputs, deletion or return on termination, IP/privacy indemnity,
liability cap with carve-outs, audit rights, subprocessor notice, and
security commitments. Missing clauses become red flags with severity and a
concrete ask; weak versions (slow deletion, cap without carve-outs, thin
cap) lose points. If the vendor trains on customer data, the decision is
**PAUSE** no matter how good the rest looks.

All vendors are fictional (ExampleVendor) and offline. Standard library
only; no keys, no live services.

## Run it

```bash
python3 scripts/demo.py
python3 scripts/eval_gate.py
uv run --with pytest python -m pytest -q
```

## Layout

- `ai_launch_contract_clause/core.py` — clause catalogue, scoring, decisions
- `tests/test_core.py` — the test suite
- `scripts/demo.py` — runnable demonstration
- `scripts/eval_gate.py` — evaluation gate (prints PASS only if checks hold)

## Honest limits

Clause presence is supplied as flags; the model does not read contract text,
judge enforceability, or weigh negotiation context. Weights are a teaching
choice, not a market standard. This is **not legal advice**; real agreements
need qualified counsel.
