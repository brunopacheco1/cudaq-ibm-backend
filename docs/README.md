# Docs

The top-level [README](../README.md) is for **users**: what this is, how to install and run it.
This folder is for **contributors** (start with [CONTRIBUTING.md](../CONTRIBUTING.md)): how the plugin works, why it is built this way, what is
next, and how to work on it.

| Page | What it answers | Kind |
|---|---|---|
| [architecture.md](architecture.md) | How does the C++ plugin work today? (incl. IBM's REST API) | Living: update with the code |
| [decisions/](decisions/) | Why is it built this way? | Records: one per decision, never rewritten |
| [roadmap.md](roadmap.md) | Where are we, what is next, what could go wrong? | Living |
| [development.md](development.md) | How do I build and test it? (Linux dev container) | Living |
| [upstream.md](upstream.md) | What should be fixed in CUDA-Q itself? | Living list |
| [maintenance.md](maintenance.md) | Which CUDA-Q versions are supported, who ports, how releases happen, end of life | Living |

## Conventions

- Header block on every page: `Date`, `Status`, `Reader`, and the tags **[V]** verified
  (source given) and **[U]** unverified.
- Numbered sections, cross-referenced with §. Code comments cite `architecture.md` sections,
  so keep those numbers stable.
- Simple, direct language. Say what is unverified.
- No duplication: a fact lives in one page and the others link to it.

## Milestone specs

Before coding a milestone, write a spec: what to build, the facts it relies on, and the test
plan. Keep it as `docs/mN-spec.md` while the milestone is in progress. When the milestone is
done, move the lasting facts into `architecture.md`, the choices into `decisions/`, and delete
the spec. Git history keeps it.

## Decision records

Write one when a choice is hard to reverse or someone will later ask "why?". Name it
`decisions/NNNN-short-title.md` and keep it to about 20-50 lines:

```markdown
# NNNN. Title

Date: YYYY-MM-DD. Status: proposed | accepted | superseded by NNNN.

## Context
## Options
## Decision
## Consequences
## Revisit when
```

Never edit an accepted record's decision. If it changes, write a new record and mark the old
one "superseded by NNNN".

| # | Decision | Date |
|---|---|---|
| [0001](decisions/0001-cudaq-routes-helper-rewrites-gates.md) | CUDA-Q routes, the ServerHelper rewrites gates (Option A) | 2026-11-06 |
| [0002](decisions/0002-build-in-linux-dev-container.md) | Build in NVIDIA's Linux dev container, not natively on macOS | 2026-11-08 |
| [0003](decisions/0003-credentials-from-environment.md) | Read IBM credentials from the environment only | 2026-11-08 |
| [0004](decisions/0004-accept-token-expiry-in-v1.md) | Accept token expiry during long polls in v1 | 2026-11-08 |
| [0005](decisions/0005-iam-login-with-libcurl.md) | Call IBM IAM with libcurl directly | 2026-11-08 |
| [0006](decisions/0006-send-openqasm3-with-physical-qubits.md) | Send OpenQASM 3 with physical qubits `$k` | 2026-11-06 |
| [0007](decisions/0007-qrmi-later-not-in-v1.md) | QRMI as a later transport, not in v1 | 2026-11-06 |
| [0008](decisions/0008-test-against-a-fake-ibm-server.md) | Test against a fake IBM server | 2026-11-08 |
| [0009](decisions/0009-route-with-cudaq-then-assign-qubits.md) | Route with CUDA-Q, then assign IBM qubits to its labels | 2026-11-10 |
| [0010](decisions/0010-measure-all-then-keep-measured-bits.md) | Measure every qubit in allocation order, then keep the measured bits | 2026-11-10 |
| [0011](decisions/0011-stop-when-properties-cannot-be-read.md) | Stop when `/properties` cannot be read (fail closed) | 2026-11-10 |
| [0012](decisions/0012-root-by-best-region-best-first-numbering.md) | Root by its best 10-qubit region, best-first numbering | 2026-11-10 |
| [0013](decisions/0013-build-against-the-pip-wheel.md) | Build the plugin against the pip wheel for CI and releases | 2026-11-10 |
| [0014](decisions/0014-first-release-for-linux-x86-64-and-aarch64.md) | The first release covers Linux x86_64 and aarch64 | 2026-11-10 |
| [0015](decisions/0015-github-release-first-settle-the-name-before-pypi.md) | Wheels on a GitHub Release first; settle the name before PyPI | 2026-11-10 |
| [0016](decisions/0016-own-simulator-in-the-fake-server.md) | The fake IBM server simulates circuits with our own small simulator | 2026-11-10 |
| [0017](decisions/0017-keep-idle-qubits-remove-dqe.md) | Keep idle qubits: remove `dqe` from the pipeline | 2026-11-10 |
| [0018](decisions/0018-refuse-emulate.md) | Refuse `emulate=True` with a clear error | 2026-11-10 |
| [0019](decisions/0019-no-observe-in-the-first-release.md) | No `cudaq.observe` in the first release; expectation values from `sample` | 2026-11-10 |
| [0020](decisions/0020-rename-to-qasm3-qpu-bridge.md) | Rename the package to qasm3-qpu-bridge | 2026-12-18 |
| [0021](decisions/0021-publish-final-versions-to-pypi.md) | Publish final versions to PyPI by trusted publishing | 2026-12-18 |
| [0022](decisions/0022-move-to-cudaq-0-17.md) | Move to CUDA-Q 0.17 only; refuse `observe` in Python; calibration once per `set_target` | 2026-12-18 |
| [0023](decisions/0023-maintenance-policy.md) | Maintenance policy: latest CUDA-Q only, ports within 6 weeks, hardware check before a final release | 2026-12-18 |
