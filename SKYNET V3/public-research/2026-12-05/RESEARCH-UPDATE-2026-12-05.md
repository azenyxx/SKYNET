# SKYNET V3 — Public Research Update | December 5, 2026

SKYNET is an **ASI-oriented research prototype**, not a demonstrated AGI or ASI system.

## Public engineering example

This minor update adds a self-contained Python demonstration of an **append-only, tamper-evident evidence chain**. Each entry commits to the prior entry and a supplied event digest using deterministic SHA-256 hashing. The example is newly written for public education; it does **not** contain SKYNET's private cognitive code or trusted runtime.

Files:

- `evidence_chain.py` — minimal immutable chain records and validation.
- `test_evidence_chain.py` — 12 focused standard-library unit tests.

Run from this directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -p 'test_*.py' -v
```

## Scope and limitations

The chain detects many forms of accidental or unauthorized rewriting **relative to a trusted previously recorded digest**. It does not independently authenticate the origin of events, establish consensus, prevent full-chain regeneration, prove schedule quality, or demonstrate learning.

Private P3 research has explored public-state contracts, scheduling, reactive replanning, and verifiable experience records under constrained experimental assumptions. These are limited engineering investigations, **not proof of generalized intelligence or improved task success**. Independent scientific qualification and trusted integration remain separate gates.
