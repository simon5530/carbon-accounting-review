# Candidate 1.2.0 review — 2026-12-20

Status: prepared locally, NOT a GitHub push, ClawHub publication or current registry scan result. Existing public latest remains1.1.2 until exact release verification succeeds. Same repository, package path, publisher/slug and MIT-0 license; no runtime installation.

## Changes and measurements

Baseline: immutable v1.1.2 package. Run python3 tools/content_metrics.py from the repository to reproduce UTF-8 byte counts (not tokens or model latency).

- SKILL.md:9209→4573 bytes,50.34% reduction.
- README+GOVERNANCE:10406→5185 bytes,50.17% reduction, by removing repeated branch/risk declarations and retaining one set of linked details.
- Entire maintained package:90288→87645 bytes,2.93% reduction. New invariant documentation and release notes offset much of the deleted prose. **The package is not half-sized.**
- All pre-existing example bytes and source/method/Taiwan/AI/security/template files remain unchanged. Their safety and applicability requirements are reached through the short entrypoint; this structural check does not prove equal model behavior.

The algorithmic recommendation is one indexed extraction per immutable source snapshot, followed by record lookups and batched checks. Its S versus N×S extraction bound assumes previously redundant full rereads, stable authorized sources and correct identity keys. A synthetic N=S=100 case has100× fewer extraction operations, **not100× measured runtime**; no extractor/cache is shipped. Mandatory current-official-source checks are not skipped. Parallel work must be independent read-only authorized checks; synthesis/writes remain serialized.

## Invariants and proof boundaries

The package [contracts](../skill/carbon-accounting-review/references/invariants.md) identify14 assumptions: authority, record completeness/multiplicity, unknowns, split verdicts, units, characterization/allocation, Scope2 alternatives, gross/net, comparison causality, current applicable authority, framework/role separation, attributed assertions, evidence-bounded PASS, and reuse identity/invalidation.

Under exact rational arithmetic and compatible units, q kWh×f kg/kWh÷1000 equals (q÷1000) MWh×(1000f) kg/MWh÷1000: both simplify to qf/1000 tonnes. This proves conversion equivalence under the premises, not a source factor's correctness. A four-status reference model is exhausted over its eight reviewed/evidence/consistency Boolean combinations; it does not prove the language model follows that model. Equal deltas with different divestment/operational histories constructively disprove inference of cause from a total alone. None is an exhaustive formal verification of the skill or host.

## Verification

- make check:21 allowlisted text files and56 local links pass.
- make test:43 tests pass (30 previous regressions plus11 synthetic math/contract/document guards and2 public-document-scope tests). The unit-scaling test enumerates2121 exact rational pairs; it is bounded regression evidence, not a universal empirical accuracy result.
- Existing fixture bytes unchanged, checked against the tag; no production factors, client records, licensed standards, private logs or host paths added.
- Independent read-only functional delta review accepted the shortened package with limits; it did not execute tests or establish model equivalence. Main executed all43 tests. The review identified the repository checker reading private review Markdown; the checker now reads only curated public document roots, with synthetic unreadable-private-file and symlink rejection regressions.
- Version-aware packaging and dry-run are separate checks. Final payload hashes, secret scan, approval and remote availability/byte verification must be recorded before publication is called complete.

No new model trial, current-law research, real-client review, runtime injection test, independent security certification, full formal proof or end-to-end speed measurement is claimed. Historical AI behavioral trials remain PARTIAL.
