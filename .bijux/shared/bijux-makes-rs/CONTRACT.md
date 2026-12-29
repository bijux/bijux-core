# Shared Rust Make Contract

`bijux-makes-rs` provides reusable Rust gate execution for Bijux Cargo
workspaces. It is loaded by `bijux-makes` when the repository enables the
`rust` component.

## Public Targets

- `format-rs`: apply `cargo fmt`.
- `fmt-rs`: verify `cargo fmt`.
- `lint-rs`: run workspace Clippy with warnings denied.
- `test-rs`: run the configured fast nextest lane.
- `test-slow-rs`: run the configured slow nextest lane.
- `test-all-rs`: run all tests, including ignored tests.
- `audit-rs`: run cargo-deny and cargo-audit.
- `coverage-rs`: generate nextest coverage, LCOV, and summary reports.
- `rustdoc-check`: build workspace Rust documentation with warnings denied.
- `test-all-frozen`, `lint-frozen`, and `audit-frozen`: launch the
  corresponding gate from a pinned commit.
- `doctor-rs`: verify required Rust inputs and tools.

The generic `format`, `fmt`, `lint`, `test`, `test-slow`, `test-all`, `audit`,
`security`, and `coverage` targets aggregate these Rust targets through the
common contract.

Complete Rust test gates run up to eight tests concurrently by default.
Repositories may set `NEXTEST_THREADS_ALL` when a documented resource limit
requires a different value. Test groups may still serialize tests that share
mutable repository state.

## Required Repository Inputs

- `Cargo.toml`
- `configs/rust/nextest.toml`
- `configs/rust/deny.toml`

`configs/rust/nextest-slow-roster.txt` is optional. Non-comment lines are exact
nextest test names assigned to the slow lane.

## Repository Hooks

Repositories retain domain policy through prerequisite variables:

```make
RUST_FMT_PREREQUISITES
RUST_LINT_PREREQUISITES
RUST_TEST_PREREQUISITES
RUST_TEST_SLOW_PREREQUISITES
RUST_TEST_ALL_PREREQUISITES
RUST_AUDIT_PREREQUISITES
RUST_COVERAGE_PREREQUISITES
RUSTDOC_PREREQUISITES
```

These hooks must name real Make targets. The shared executor does not provide
fallbacks for missing tools or configured targets.

## Artifact Contract

Rust output is contained under `artifacts/rust/` by default:

```text
artifacts/rust/
  audit/<run-id>/report.txt
  cargo/home/
  coverage/<run-id>/
  fmt/<run-id>/report.txt
  lint/<run-id>/report.txt
  nextest/config/
  target/
  test/<run-id>/
  tmp/
```

The executor rejects an artifact root outside the repository's `artifacts/`
boundary.

## Effective selection and reuse

The opt-in [effective gate report](../bijux-makes/gate_reporting/CONTRACT.md)
derives selected tests from native nextest JSON and reconciles fresh JUnit.
`RUST_TEST_PACKAGES` selects exact native names; its empty default retains the
workspace. `RUST_TEST_EXCLUDE_PACKAGES` records an explicit workspace exclusion.
Prerequisites and existing slow expressions remain authoritative. Fast subsets,
omitted ignored tests and empty selection cannot complete a test gate.

Reused native archives require source, locks, compiler, target, features,
configuration and byte identity before extraction. Legacy launch/status files
alone do not establish that population or a complete release decision.
