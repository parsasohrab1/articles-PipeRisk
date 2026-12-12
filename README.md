# PipeRisk — PHMSA pipeline incident risk screening

**Host note:** Product repository for the accompanying manuscript; TRL5 evidence below.

**Author:** Mohammad Parsa Sohrabi <oil.ms.sohrabi@gmail.com>
**Affiliation:** Petro Pala Toos, Tehran, Iran; Parsa International Group, Istanbul, Turkey
**Slug:** `piperisk`

## TRL claim (honest)

TRL5 — integrated prototype validated on real PHMSA pipeline incident records (n=7588) in a relevant operational-replay environment (year-ordered streaming risk scoring with latency/drift/failure-case reporting), with leave-one-system-type-out and external validation transferring a Gas Transmission–trained model to Hazardous Liquids and Gas Distribution incidents. Not operator integrity-management deployment.

## Evidence table

| Evidence | Present | Location |
|---|---|---|
| Download script | yes | scripts/download_data.py |
| Integrated prototype + results | yes | run.py, results/, figures/ |
| Unit tests | yes | tests/ |
| Held-out / temporal / LOO splits | yes | results.json |
| External independent dataset/unit | yes | results.json external_validation |
| Operational replay (latency/drift/failures) | yes | results.json operational_replay |
| environment.lock | yes | environment.lock |

## One-command run

```bash
python scripts/download_data.py && python run.py && python -m pytest -q
```
