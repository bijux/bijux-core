# bijux-core

<!-- bijux-core-badges:generated:start -->
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-0F766E)](https://github.com/bijux/bijux-core/blob/main/LICENSE)
[![CI](https://github.com/bijux/bijux-core/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/bijux/bijux-core/actions/workflows/ci.yml?query=branch%3Amain)
[![Docs](https://github.com/bijux/bijux-core/actions/workflows/deploy-docs.yml/badge.svg?branch=main)](https://github.com/bijux/bijux-core/actions/workflows/deploy-docs.yml?query=branch%3Amain)
[![Crates Publish](https://github.com/bijux/bijux-core/actions/workflows/release-crates.yml/badge.svg?branch=main)](https://github.com/bijux/bijux-core/actions/workflows/release-crates.yml)
[![PyPI Publish](https://github.com/bijux/bijux-core/actions/workflows/release-pypi.yml/badge.svg?branch=main)](https://github.com/bijux/bijux-core/actions/workflows/release-pypi.yml)
[![GHCR Publish](https://github.com/bijux/bijux-core/actions/workflows/release-ghcr.yml/badge.svg?branch=main)](https://github.com/bijux/bijux-core/actions/workflows/release-ghcr.yml)
[![GitHub Release](https://github.com/bijux/bijux-core/actions/workflows/release-github.yml/badge.svg?branch=main)](https://github.com/bijux/bijux-core/actions/workflows/release-github.yml)
[![Release](https://img.shields.io/github/v/release/bijux/bijux-core?display_name=tag&label=release)](https://github.com/bijux/bijux-core/releases)
[![GHCR packages](https://img.shields.io/badge/ghcr-6%20packages-181717?logo=github)](https://github.com/bijux?tab=packages&repo_name=bijux-core)
[![Public crates](https://img.shields.io/badge/public%20crates-6-2563EB)](https://github.com/bijux/bijux-core/tree/main/crates)

[![bijux-cli](https://img.shields.io/crates/v/bijux-cli?label=bijux--cli&logo=rust)](https://crates.io/crates/bijux-cli)
[![bijux-dag-artifacts](https://img.shields.io/crates/v/bijux-dag-artifacts?label=artifacts&logo=rust)](https://crates.io/crates/bijux-dag-artifacts)
[![bijux-dag-core](https://img.shields.io/crates/v/bijux-dag-core?label=core&logo=rust)](https://crates.io/crates/bijux-dag-core)
[![bijux-dag-runtime](https://img.shields.io/crates/v/bijux-dag-runtime?label=runtime&logo=rust)](https://crates.io/crates/bijux-dag-runtime)
[![bijux-dag-app](https://img.shields.io/crates/v/bijux-dag-app?label=app&logo=rust)](https://crates.io/crates/bijux-dag-app)
[![bijux-dag-cli](https://img.shields.io/crates/v/bijux-dag-cli?label=bijux--dag&logo=rust)](https://crates.io/crates/bijux-dag-cli)
[![bijux-cli](https://img.shields.io/pypi/v/bijux-cli?label=bijux--cli&logo=pypi)](https://pypi.org/project/bijux-cli/)

[![bijux-cli](https://img.shields.io/badge/bijux--cli-ghcr-181717?logo=github)](https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-cli)
[![bijux-dag-artifacts](https://img.shields.io/badge/artifacts-ghcr-181717?logo=github)](https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-artifacts)
[![bijux-dag-core](https://img.shields.io/badge/core-ghcr-181717?logo=github)](https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-core)
[![bijux-dag-runtime](https://img.shields.io/badge/runtime-ghcr-181717?logo=github)](https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-runtime)
[![bijux-dag-app](https://img.shields.io/badge/app-ghcr-181717?logo=github)](https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-app)
[![bijux-dag-cli](https://img.shields.io/badge/bijux--dag-ghcr-181717?logo=github)](https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-cli)

[![Repository docs](https://img.shields.io/badge/docs-repository-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-core/)
[![bijux-cli docs](https://img.shields.io/badge/docs-bijux--cli-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-core/bijux-cli/packages/bijux-cli/)
[![bijux-dag-artifacts docs](https://img.shields.io/badge/docs-artifacts-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-artifacts/)
[![bijux-dag-core docs](https://img.shields.io/badge/docs-core-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-core/)
[![bijux-dag-runtime docs](https://img.shields.io/badge/docs-runtime-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-runtime/)
[![bijux-dag-app docs](https://img.shields.io/badge/docs-app-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-app/)
[![bijux-dag-cli docs](https://img.shields.io/badge/docs-bijux--dag-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-cli/)
[![bijux-cli-python docs](https://img.shields.io/badge/docs-bijux--cli--python-2563EB?logo=materialformkdocs&logoColor=white)](https://bijux.io/bijux-core/bijux-cli/packages/bijux-cli-python/)
<!-- bijux-core-badges:generated:end -->

`bijux-core` ships two command-line products for operations that must remain
explainable. `bijux` resolves one command through built-in, mounted-app,
plugin, or delegated execution and preserves its process result. `bijux-dag`
validates and executes a graph, then retains the identities, attempts,
artifacts, and integrity records required for later verification. Contracts
and private verification tools keep those claims aligned with the shipped
binaries.

Choose by the durable result you need: use `bijux` when stdout, stderr, exit
status, and command-owned state are the result; use `bijux-dag` when the result
must also survive as a replayable, comparable run record.

## Choose The Runtime

The commands share release governance, but they are installed separately and
do not route through one another.

| Needed outcome | Product and install | Durable result | Boundary |
| --- | --- | --- | --- |
| execute or extend one command runtime | `bijux` via `cargo install bijux-cli` or `python -m pip install bijux-cli` | streams, exit status, and optional governed CLI state | does not install or embed `bijux-dag` |
| execute and investigate a dependency graph | `bijux-dag` via `cargo install bijux-dag-cli` | validated plan, attempt history, run manifest, declared artifacts, traces, and integrity status | does not expose `bijux` plugins, configuration, history, memory, or REPL state |

`bijux-dev`, the executable specifications, and governed reports are repository
maintenance surfaces. They are not additional end-user products.

```mermaid
flowchart TB
    request["operator or automation"]

    subgraph command["Command result"]
        bijux["bijux"]
        route["owned route or delegated process"]
        streams["stdout · stderr · exit status"]
        state["optional governed local state"]
        bijux --> route --> streams
        route --> state
    end

    subgraph workflow["Workflow result"]
        dag["bijux-dag"]
        plan["validated graph and plan"]
        execute["bounded backend execution"]
        run["retained run directory"]
        proof["manifest · traces · artifacts · integrity"]
        dag --> plan --> execute --> run --> proof
    end

    request --> bijux
    request --> dag
    proof -. "verify · compare · replay" .-> plan
```

The two products deliberately finish at different boundaries. A `bijux`
operation is accepted through its process result and any command-owned state.
A `bijux-dag` operation also retains graph, attempt, artifact, and integrity
evidence because verification, comparison, and replay depend on more than
console output.

The current workspace release line is `0.4.1`.

`bijux-dag` v0.4.1 is a local-first DAG runtime for reproducible workflows
with explicit graph contracts, deterministic execution records, verified
artifacts, cache explanation, and replayable run bundles.

## DAG Release Boundary

The machine-readable release authority is
[`contracts/foundation/dag_release_truth_table.v1.json`](https://github.com/bijux/bijux-core/blob/main/contracts/foundation/dag_release_truth_table.v1.json).

### `bijux-dag` v0.4.x Surface Truth Table

| Class | Current boundary |
| --- | --- |
| stable | visible `bijux-dag --help` commands plus bounded local, container, shared-filesystem SLURM, and Kubernetes Job execution |
| experimental | callable explicit-path helpers outside the compatibility promise |
| simulated | modeled namespaces inventoried with `commands --lane simulated` and gated by `BIJUX_DAG_ENABLE_SIMULATED=1` |
| internal | maintainer routes inventoried with `commands --lane internal` and gated by `BIJUX_DAG_ENABLE_INTERNAL=1` |
| unreleased | generic HPC, public remote workers, scheduler services, and public enterprise or federation APIs |

Use the [Release Boundary](https://bijux.io/bijux-core/bijux-dag/foundation/release-boundary/) for
operator decisions, the [v0.4.0 Release Notes](https://bijux.io/bijux-core/bijux-dag/operations/v0-4-0-release-notes/)
for the shipped release, and [Future Direction](https://bijux.io/bijux-core/bijux-dag/foundation/future-direction/)
only for capability promotion criteria beyond the current contract.

## Install And Verify

```bash
cargo install bijux-cli
bijux --help
bijux doctor
```

Install the DAG command only when the workflow runtime is required:

```bash
cargo install bijux-dag-cli
bijux-dag --help
bijux-dag commands
```

The PyPI package is an alternative distribution of `bijux`; it does not install
`bijux-dag`. The Python DAG helpers invoke an independently installed
`bijux-dag` process and do not embed the runtime. See the
[Python package boundary](https://github.com/bijux/bijux-core/blob/main/crates/bijux-cli-python/README.md) before depending
on that process client.

The first commands establish different facts:

| Command | What a successful result establishes |
| --- | --- |
| `bijux --help` | the native command is installed and its visible route inventory can be rendered |
| `bijux doctor` | the CLI can evaluate its local runtime, configuration, state, and extension health |
| `bijux-dag commands` | the installed DAG binary can report its supported command lanes |
| `bijux-dag doctor` | the DAG runtime can inspect the local execution prerequisites it owns |

None of these commands proves an optional backend is available. Container,
SLURM, and Kubernetes execution each have additional environment contracts in
the [DAG operations handbook](https://bijux.io/bijux-core/bijux-dag/operations/).

## Get A Useful Result

For the root runtime, inspect a typed configuration contract without changing
local state:

```bash
mkdir -p artifacts
bijux config schema cli --format json --no-pretty \
  > artifacts/cli-config-schema.json
```

The result is suitable for automation because the command uses the same route,
schema registry, structured envelope, and exit semantics as other built-in
operations. It does not prove that a plugin or mounted application is safe or
available.

For the workflow runtime, use the repository demonstration:

```bash
make dag-demo
```

The demonstration produces a cold run, a cache-aware warm run, a replay, an
artifact inspection, and strict verification beneath `artifacts/dag-demo/`.
The meaningful result is the combination of the graph, command envelopes, run
directories, declared artifact, and verification status—not the console
message alone.

| Result you need | First evidence | Stronger evidence |
| --- | --- | --- |
| one `bijux` route is callable | structured command result and exit status | route-specific state or delegated-process diagnostics |
| configuration is understood | schema plus `config explain` provenance | validation against the exact environment and project |
| a DAG is accepted | validation envelope | deterministic plan and identity |
| a DAG run completed | run envelope and terminal status | strict run verification and domain-specific output assertions |
| a run can be reused | cache or replay decision | matching identities, integrity proofs, and semantic comparison |

## From Workflow To Evidence

A DAG run is not only a process invocation. The runtime validates the graph,
constructs a deterministic plan, executes eligible nodes, and retains the
identity and artifact records required for inspection or replay.

```mermaid
flowchart LR
    source["workflow source"]
    validate["validate and canonicalize"]
    plan["construct execution plan"]
    execute["execute through selected backend"]
    retain["retain manifests, traces, and artifacts"]
    inspect["verify, explain, compare, or replay"]

    source --> validate --> plan --> execute --> retain --> inspect
    retain -. verified replay input .-> plan
```

From a source checkout, the shortest repository-owned demonstration is:

```bash
make bootstrap
make dag-demo
```

The demonstration writes beneath `artifacts/dag-demo/`; it does not modify
product source or turn local output into checked-in evidence. Follow the
[first-run tutorial](https://bijux.io/bijux-core/bijux-dag/operations/first-run-tutorial/) for the
commands that inspect the resulting run directory and verify its artifacts.

## Operational Trust Boundaries

| Boundary | Current guarantee | Important limit |
| --- | --- | --- |
| CLI extensions | manifests, namespaces, compatibility, lifecycle, output, and bounded execution are validated | plugins execute with the current user’s filesystem and network authority; the CLI is not a sandbox |
| DAG identity | graph, plan, runtime, adapter, and retained artifact identities are recorded for comparison and replay | equal source text alone does not prove equivalent execution |
| retained evidence | terminal state, traces, manifests, and declared artifacts are integrity-checked through owned contracts | a console log by itself is not a replay or artifact proof |
| execution backends | local, container, shared-filesystem SLURM, and Kubernetes Job lanes have explicit contracts | backend selection does not create isolation or infrastructure that the host does not provide |
| performance | named scenarios have owned baselines, thresholds, and evidence classes | repository measurements are not universal capacity or production-sizing claims |

Read [CLI Security and Safety](https://bijux.io/bijux-core/bijux-cli/operations/security-and-safety/)
before executing third-party plugins. Read
[DAG Execution Security and Isolation](https://bijux.io/bijux-core/bijux-dag/operations/security-isolation-truth/)
before treating a backend, container, or path policy as a security boundary.

## What The Repository Proves

The repository proves more than command availability:

- deterministic route, stream, exit, and local-state contracts for `bijux`;
- graph admission, resource-aware scheduling, timeout, cancellation, retry,
  cache, and backend lifecycle policy for `bijux-dag`;
- rooted run storage, declared-output authorization, hashes, lineage,
  import/export checks, and replay evidence;
- local, container, shared-filesystem SLURM, and Kubernetes Job contracts with
  explicit infrastructure and isolation limits;
- repository-owned test selection, documentation publication, security,
  packaging, release, and incident-recovery controls.

Each proof is bounded by its selected command, backend, evidence, environment,
and source revision; none is a blanket production claim. The
[DAG execution model](https://bijux.io/bijux-core/bijux-dag/architecture/execution-model/) explains
runtime authority, while the
[Maintainer handbook](https://bijux.io/bijux-core/bijux-dev/) explains how repository and
release claims are proved.

## Package Families

<!-- bijux-core-package-map:generated:start -->
The public package families in this repository are:

| Package | Purpose | Links |
| --- | --- | --- |
| `bijux-cli` | Public Rust runtime for the `bijux` command surface, including routing, runtime behavior, and deterministic output contracts. | <a href="https://crates.io/crates/bijux-cli"><img alt="Crates.io" src="https://img.shields.io/crates/v/bijux-cli?label=crates.io&logo=rust" height="18"></a> <a href="https://docs.rs/bijux-cli"><img alt="Rust docs" src="https://img.shields.io/badge/rust--docs-bijux--cli-DEA584?logo=rust&logoColor=white" height="18"></a> <a href="https://pypi.org/project/bijux-cli/"><img alt="PyPI" src="https://img.shields.io/pypi/v/bijux-cli?label=PyPI&logo=pypi" height="18"></a> <a href="https://bijux.io/bijux-core/bijux-cli/packages/bijux-cli/"><img alt="Docs" src="https://img.shields.io/badge/docs-bijux--cli-2563EB?logo=materialformkdocs&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-cli"><img alt="GHCR" src="https://img.shields.io/badge/bijux--cli-ghcr-181717?logo=github&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/tree/main/crates/bijux-cli"><img alt="Source" src="https://img.shields.io/badge/source-181717?logo=github&logoColor=white" height="18"></a> |
| `bijux-dag-artifacts` | Artifact identity, storage layout, retention, integrity, and lineage helpers for retained DAG run evidence. | <a href="https://crates.io/crates/bijux-dag-artifacts"><img alt="Crates.io" src="https://img.shields.io/crates/v/bijux-dag-artifacts?label=crates.io&logo=rust" height="18"></a> <a href="https://docs.rs/bijux-dag-artifacts"><img alt="Rust docs" src="https://img.shields.io/badge/rust--docs-artifacts-DEA584?logo=rust&logoColor=white" height="18"></a> <a href="https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-artifacts/"><img alt="Docs" src="https://img.shields.io/badge/docs-artifacts-2563EB?logo=materialformkdocs&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-artifacts"><img alt="GHCR" src="https://img.shields.io/badge/artifacts-ghcr-181717?logo=github&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/tree/main/crates/bijux-dag-artifacts"><img alt="Source" src="https://img.shields.io/badge/source-181717?logo=github&logoColor=white" height="18"></a> |
| `bijux-dag-core` | Deterministic graph kernel for parsing, validation, canonicalization, planning, and semantic identity. | <a href="https://crates.io/crates/bijux-dag-core"><img alt="Crates.io" src="https://img.shields.io/crates/v/bijux-dag-core?label=crates.io&logo=rust" height="18"></a> <a href="https://docs.rs/bijux-dag-core"><img alt="Rust docs" src="https://img.shields.io/badge/rust--docs-core-DEA584?logo=rust&logoColor=white" height="18"></a> <a href="https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-core/"><img alt="Docs" src="https://img.shields.io/badge/docs-core-2563EB?logo=materialformkdocs&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-core"><img alt="GHCR" src="https://img.shields.io/badge/core-ghcr-181717?logo=github&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/tree/main/crates/bijux-dag-core"><img alt="Source" src="https://img.shields.io/badge/source-181717?logo=github&logoColor=white" height="18"></a> |
| `bijux-dag-runtime` | Execution engine and replay policy layer for DAG runs, cache decisions, and retained runtime diagnostics. | <a href="https://crates.io/crates/bijux-dag-runtime"><img alt="Crates.io" src="https://img.shields.io/crates/v/bijux-dag-runtime?label=crates.io&logo=rust" height="18"></a> <a href="https://docs.rs/bijux-dag-runtime"><img alt="Rust docs" src="https://img.shields.io/badge/rust--docs-runtime-DEA584?logo=rust&logoColor=white" height="18"></a> <a href="https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-runtime/"><img alt="Docs" src="https://img.shields.io/badge/docs-runtime-2563EB?logo=materialformkdocs&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-runtime"><img alt="GHCR" src="https://img.shields.io/badge/runtime-ghcr-181717?logo=github&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/tree/main/crates/bijux-dag-runtime"><img alt="Source" src="https://img.shields.io/badge/source-181717?logo=github&logoColor=white" height="18"></a> |
| `bijux-dag-app` | Application orchestration and response-shaping layer that turns DAG runtime behavior into user-facing workflows. | <a href="https://crates.io/crates/bijux-dag-app"><img alt="Crates.io" src="https://img.shields.io/crates/v/bijux-dag-app?label=crates.io&logo=rust" height="18"></a> <a href="https://docs.rs/bijux-dag-app"><img alt="Rust docs" src="https://img.shields.io/badge/rust--docs-app-DEA584?logo=rust&logoColor=white" height="18"></a> <a href="https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-app/"><img alt="Docs" src="https://img.shields.io/badge/docs-app-2563EB?logo=materialformkdocs&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-app"><img alt="GHCR" src="https://img.shields.io/badge/app-ghcr-181717?logo=github&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/tree/main/crates/bijux-dag-app"><img alt="Source" src="https://img.shields.io/badge/source-181717?logo=github&logoColor=white" height="18"></a> |
| `bijux-dag-cli` | Installable `bijux-dag` command package for validating, running, replaying, and inspecting DAG workflows. | <a href="https://crates.io/crates/bijux-dag-cli"><img alt="Crates.io" src="https://img.shields.io/crates/v/bijux-dag-cli?label=crates.io&logo=rust" height="18"></a> <a href="https://docs.rs/bijux-dag-cli"><img alt="Rust docs" src="https://img.shields.io/badge/rust--docs-bijux--dag-DEA584?logo=rust&logoColor=white" height="18"></a> <a href="https://bijux.io/bijux-core/bijux-dag/packages/bijux-dag-cli/"><img alt="Docs" src="https://img.shields.io/badge/docs-bijux--dag-2563EB?logo=materialformkdocs&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/pkgs/container/bijux-core%2Fbijux-dag-cli"><img alt="GHCR" src="https://img.shields.io/badge/bijux--dag-ghcr-181717?logo=github&logoColor=white" height="18"></a> <a href="https://github.com/bijux/bijux-core/tree/main/crates/bijux-dag-cli"><img alt="Source" src="https://img.shields.io/badge/source-181717?logo=github&logoColor=white" height="18"></a> |
<!-- bijux-core-package-map:generated:end -->

### Private Support Packages

Three workspace packages are intentionally excluded from crates.io:

| Package | Repository responsibility | Contract |
| --- | --- | --- |
| `bijux-cli-python` | builds and tests the public Python distribution without becoming a separate Cargo release | [Python package contracts](https://github.com/bijux/bijux-core/blob/main/crates/bijux-cli-python/docs/CONTRACTS.md) |
| `bijux-dag-testkit` | provides deterministic fixtures and assertions to repository tests only | [Testkit contracts](https://github.com/bijux/bijux-core/blob/main/crates/bijux-dag-testkit/docs/CONTRACTS.md) |
| `bijux-dev` | implements repository governance, report generation, and release evidence | [Maintainer contracts](https://github.com/bijux/bijux-core/blob/main/crates/bijux-dev/docs/CONTRACTS.md) |

Private means unavailable as a crates.io dependency. It does not mean
unsupported or ungoverned: each package has an explicit boundary and focused
verification.

The canonical package publication boundary lives in
[`docs/bijux-core/foundation/package-boundary.md`](https://bijux.io/bijux-core/bijux-core/foundation/package-boundary/)
and `contracts/foundation/workspace_package_boundary.v1.json`.

## Develop The Repository

The source checkout declares its development requirements directly:

| Requirement | Authority | Used for |
| --- | --- | --- |
| Rust `1.88.0` with `rustfmt` and Clippy | `rust-toolchain.toml`, consistent with the workspace `rust-version` | Rust builds, tests, lint, docs.rs-compatible API checks, and native Python builds |
| CPython 3.11 or newer | `crates/bijux-cli-python/pyproject.toml` | Python distribution, bridge, lint, and tests |
| repository-managed Python environment | `make bootstrap` under `artifacts/python/` | reproducible local Python and documentation tools |
| optional Docker, Podman, SLURM, or Kubernetes access | owning DAG backend guide | backend-specific execution only |

Generated CI and release workflows select their own hosted toolchains. Those
values must satisfy the workspace minimum and are governed through
`bijux-std`; the root README does not override them or imply alignment merely
because local development is pinned.

```bash
make bootstrap
make doctor
make test
```

`make test` runs the fast Rust lane and Python tests not marked `nightly`.
It does not run governed slow Rust tests, ignored Rust tests, Python nightly
tests, documentation checks, or lint. Use
[Testing And Validation](https://bijux.io/bijux-core/bijux-core/operations/testing-and-validation/)
to select a broader lane without overstating what passed.

Before review, add the gates owned by the changed surface. Documentation
changes require `make docs-check`; Rust API and behavior changes require lint
and the relevant focused or broad Rust lane; Python bridge changes require the
Python checks in addition to Rust verification.

## Find Operational Truth

| Question | Authority |
| --- | --- |
| how do I run a checked-in workflow? | [Executable Examples](https://bijux.io/bijux-core/bijux-dag/interfaces/runnable-examples/) |
| which retained files prove a run? | [Run Evidence Layout](https://bijux.io/bijux-core/bijux-dag/interfaces/run-evidence-layout/) |
| what makes two runs equivalent? | [Reproducibility Model](https://bijux.io/bijux-core/bijux-dag/interfaces/reproducibility-model/) |
| what isolation is actually enforced? | [Execution Security And Isolation](https://bijux.io/bijux-core/bijux-dag/operations/security-isolation-truth/) |
| how are repository docs divided? | [Documentation System](https://bijux.io/bijux-core/bijux-core/foundation/documentation-system/) |
| which package owns a behavior? | [Package Ownership](https://bijux.io/bijux-core/bijux-core/governance/package-ownership/) and the owning crate's contracts page |
| how do maintainers validate changes? | [Maintainer handbook](https://bijux.io/bijux-core/bijux-dev/) |

Use the public handbook for supported behavior, the owning crate contract for
implementation boundaries, and a completed run or gate for revision-specific
evidence. A generated report records an observation; it cannot broaden the
release boundary or make a private command public.

## License

Apache-2.0 ([`LICENSE`](https://github.com/bijux/bijux-core/blob/main/LICENSE)).
