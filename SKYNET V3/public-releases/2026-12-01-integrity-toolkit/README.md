# SKYNET V3 — Public Release Integrity Toolkit

**Release date:** December 1, 2026  
**Status:** Standalone public reference tooling (not a cognitive-core release)

## Purpose

This release shares a small, independently authored Python utility for checking file integrity against a SHA-256 manifest and a focused regression suite. It demonstrates an auditable *public-release verification workflow* without disclosing protected SKYNET cognitive systems, runtime implementation or confidential evidence.

## Included

- `src/manifest_verify.py`: standard-library SHA-256 manifest verifier with path traversal, duplicate-entry and symlink refusal.
- `tests/test_manifest_verify.py`: 8 standard-library unit tests covering success, tampering and malformed inputs.
- `SHA256SUMS`: digests for the three files above and this README (the manifest does not hash itself).

## Quick start

From this directory, run:

```bash
python3 -m unittest discover -s tests -v
python3 src/manifest_verify.py . SHA256SUMS
```

The command checks the declared files. It does **not** prove the manifest itself is authentic; verify the manifest or ZIP digest through an independently trusted channel before relying on it. It also does not scan for unlisted or confidential files. Review the entire release payload before publishing.

## Scope and limitations

This is **new standalone reference tooling**. It is not extracted from protected P1/RC1 or the SKYNET private cognitive core, is not connected to the SKYNET runtime, and does not reproduce its planning, adaptation, memory, governance, secrets, safety mechanisms or experimental data.

This publication does not establish successful adaptive learning, AGI/ASI capability, production security certification, Security 002B closure or P2 qualification. The larger SKYNET V3 program remains an ASI-oriented research prototype; evaluation boundaries remain explicit.

## Responsible publication

No private checkpoint archives, embedded release chains, credentials, private snapshots, task generators, challenge details, undisclosed security findings or sealed held-out datasets are included. Do not publish files from private research workspaces without a separate security and privacy review.

**License:** No license grant is included in this package. Apply a project-approved license separately if public reuse is desired.
