# Carbon Accounting Review

A portable, evidence-led Agent Skill for reviewing GHG inventories, carbon disclosures and product-footprint methods.

**Author:** Simon Huang · **License:** [MIT-0](LICENSE) · **First release:** 2026-11-12

[ClawHub release](https://clawhub.ai/simon5530/skills/carbon-accounting-review) · [Skill instructions](skill/carbon-accounting-review/SKILL.md) · [Examples](skill/carbon-accounting-review/examples/README.md) · [Release workflow](docs/RELEASING.md)

## Source of truth

Local Git is the development source of truth. GitHub mirrors reviewed commits; ClawHub distributes explicitly published versions. There is no scheduled publishing, post-commit hook, automatic registry release or bidirectional overwrite.

| Location | Meaning |
|---|---|
| Local Git / GitHub main | Current development, possibly containing changes labelled Unreleased |
| Git tag v1.1.0 | Reconstructed source snapshot verified against the already published ClawHub 1.1.0; not its original publishing commit |
| Git tag v1.1.1 | Approved patch source at6bae987;18maintained files |
| Git tag v1.1.2 | Reviewed Taiwan branch source at832c200;20 maintained text files |
| Git tag v1.2.0 | Approved concise/invariant-contract source at3d903e3;21 maintained text files |
| ClawHub 1.2.0 | Current latest verified on2026-12-20;21 maintained file sizes/SHA-256 match v1.2.0 and GitHub archive |
| ClawHub 1.1.2 | Public latest verified on 2026-12-13; all 20 maintained SHA-256 values match v1.1.2; display-name formatting mismatch recorded |
| ClawHub 1.1.1 | Previous release verified on 2026-11-29; all 18 maintained file SHA-256 values match v1.1.1 |
| ClawHub 1.1.0 | Previous verified public baseline |

GitHub main and the latest registry release need not be identical between releases. At release time, compare the **same version, Git commit, file list and SHA-256 values**. Registry-generated skill-card.md is not maintained source.

## Current verified release1.2.0 (2026-12-20)

ClawHub latest is1.2.0. All21 maintained file sizes/SHA-256 match approved source3d903e3 at v1.2.0 and the independently downloaded GitHub archive. [Release byte receipt](release-manifests/1.2.0.json) and [publication/scan qualifications](.github/publication-1.2.0.json) record the exact identity; [hosted source CI](https://github.com/simon5530/carbon-accounting-review/actions/runs/50563191552) succeeded. The tag remains the package source commit, not this later administrative receipt commit.

The entrypoint is50.34% shorter and14 invariant/counterexample contracts are explicit; see [review and exact limits](docs/REVIEW_1.2.0.md). All43 repository tests pass; no runtime speedup, new model trial or exhaustive formal verification is claimed. No executable was added to the skill. Aggregate ClawHub verification passes/benign, but Skillspector retains5 findings (MEDIUM/CAUTION), including matches to negated safeguards and license/formatting language. No server-resolved GitHub provenance is stored; registry status is unsigned. The existing display-name formatting limitation persists. No duplicate upload or runtime installation occurred.

## Historical1.1.2 verification (2026-12-13)

At the2026-12-13 check, version1.1.2 was public and latest on ClawHub. All 20 maintained file SHA-256 values match immutable source commit 832c200c51fa8e3473fffd9701b0ab56cc91c0f1 at annotated tag v1.1.2; see the [verification receipt](release-manifests/1.1.2.json). GitHub source/tag were pushed, and [hosted CI](https://github.com/simon5530/carbon-accounting-review/actions/runs/49123555075) succeeded. One registry submission was made; pending processing was not treated as publication.

The release adds conditional Taiwan authority/program routing and sixteen synthetic expected-review cases. See the [source comparison and limitations](docs/TAIWAN_REVIEW_1.1.2.md). Thirty repository/static-regression tests pass; these are not model trials, legal conformity or security certification.

**Display-name limitation:** the CLI explicitly requested Carbon Accounting Review, but the public registry saved carbon-accounting-review. The version suffix is removed, but the requested human-readable formatting is not achieved. Cause is unverified; no additional version or unsupported name mutation was attempted. The slug, URL and prior release history remain unchanged.

## What the skill does

- Trace boundaries, source coverage, factors, units, GWP basis and calculation evidence.
- Separate location-based / market-based Scope 2 and arithmetic / contractual eligibility.
- Produce findings with source locators, missing evidence and professional-review limits.
- Optionally triage AI transparency questions by jurisdiction, role, use and date.
- For Taiwan engagements, distinguish organizational reporting, product-label/PCR approval and coefficient use/database admission with the appropriate current official sources.

It is not a carbon calculator, emissions-factor database, audit opinion, legal opinion, certification or production-validated compliance classifier. Small synthetic examples are not accuracy benchmarks. Prior bounded model trials remain **PARTIAL**; this Git migration does not add behavioral validation.

## Use the skill

Read the [package README](skill/carbon-accounting-review/README.md) and [security policy](skill/carbon-accounting-review/SECURITY.md). Begin with synthetic examples, not confidential client files. Use your host's supported Agent Skill installation flow; capabilities and data-processing permissions remain the host's responsibility.

Only the directory **skill/carbon-accounting-review/** is the ClawHub package. Repository tools, CI, tests and release records are maintainer tooling, not executable content shipped in the skill.

## Maintain locally

Requires Git and Python 3.9+; the local checks use only Python's standard library. ClawHub CLI is needed only for registry verification / manual publication, and GitHub authentication for pushes.

    make check
    make test
    git add <reviewed-files>
    git commit -m "Describe the change"
    make sync

make sync validates and pushes an already committed, clean main branch. It does not commit, pull, force-push, publish to ClawHub or create a release. If the remote advanced, inspect and fast-forward normally; do not overwrite it.

## Publish a version deliberately

Follow [RELEASING.md](docs/RELEASING.md): update version and changelog, review/test, commit/tag, build an immutable allowlisted package (20 files in1.1.2;21 in candidate1.2.0), publish manually on ClawHub, then verify registry bytes against that Git tag. New GitHub commits alone never publish a ClawHub version.

See [release baseline](release-manifests/1.1.0.json), [validation scope](docs/VALIDATION.md), and [repository security policy](SECURITY.md).

## 中文工作方式

平常只維護本地 Git，再以明確的 git push／make sync 同步 GitHub。ClawHub 是「版本發布端」，不是開發工作樹：未發布修改可先存在 GitHub main，不會自動變成 ClawHub 新版。下次發布時固定版本、commit、tag 與檔案雜湊，再從 ClawHub 核對同一份內容。不要使用 clawhub sync --all，也不要把私人工作區、研究資料或 review 紀錄整批上傳。
