# 0020. Rename the package to qasm3-qpu-bridge

Date: 2026-12-18. Status: accepted.
Tags: **[V]** verified (source given), **[U]** unverified.

## Context

[Decision 0015](0015-github-release-first-settle-the-name-before-pypi.md) shipped the wheel
under the working name `cudaq-ibm` and asked to settle the name before PyPI, where a name
is hard to change.

Both names in `cudaq-ibm` belong to someone else:

- IBM **[V]** https://www.ibm.com/legal/copyright-trademark (read 2026-12-18): "Do not
  incorporate any IBM product names into your company's product names". Text-only
  references that are truthful and do not suggest a partnership are allowed.
- NVIDIA **[V]** https://www.nvidia.com/en-us/about-nvidia/legal-info/logo-brand-usage/
  (read 2026-12-18): "Do not appropriate NVIDIA intellectual trademarks (logo, names) with
  your own names." So a `cudaq-` prefix carries the same risk.

Users find a package by its description and keywords as well as its name.

## Options

- **A.** Keep `cudaq-ibm` and ask IBM and NVIDIA for permission.
- **B.** A neutral name. CUDA-Q and IBM Quantum appear only as text-only references in
  the description, keywords and README, with a "not affiliated" sentence.

## Decision (Bruno, 2026-12-18)

**B**, with the name `qasm3-qpu-bridge`. It says what the plugin does: it sends OpenQASM 3
to a QPU. It was free on PyPI on 2026-12-18 **[V]** (`pypi.org/pypi/qasm3-qpu-bridge/json`
answered 404). Bruno also asked IBM about the name; the answer is pending.

| Thing | Before | After |
|---|---|---|
| Wheel (distribution) | `cudaq-ibm` | `qasm3-qpu-bridge` |
| Import package | `cudaq_ibm_plugin` | `qasm3_qpu_bridge` |
| Environment variables | `CUDAQ_IBM_*` | `QASM3_QPU_BRIDGE_*` |
| Description | "Run CUDA-Q kernels on IBM Quantum hardware ..." | "Unofficial CUDA-Q backend for IBM Quantum hardware ... Not affiliated with IBM or NVIDIA." |

Not renamed:

- The CUDA-Q target `ibm` (`cudaq.set_target("ibm")`). It names the hardware it runs on,
  like the other CUDA-Q targets, and renaming it would break every user's code.
- The library `libcudaq-serverhelper-ibm.so` and the class `IBMServerHelper`: CUDA-Q
  finds the library by the target name **[U]** (follows the `mock_rest` example layout).
- The Python prototype in `src/cudaq_ibm` (`cudaq-ibm-backend` in the root
  `pyproject.toml`). It is a reference and is never published.
- The GitHub repository `cudaq-ibm-backend`. Only Bruno can rename it, in GitHub's
  settings; GitHub then redirects the old links. (Bruno renamed it to `qasm3-qpu-bridge`
  the same day, after this record was merged; links in the docs were updated.)

## Consequences

- PyPI does not reserve names: the name is held only once the first file is uploaded.
- A user who installed `cudaq-ibm` 0.1.0 must `pip uninstall cudaq-ibm` first, or two
  packages register the target `ibm`.
- Earlier records (architecture §9.8, roadmap M4, decision 0015) keep the old name: they
  describe what happened then.

## Revisit when

IBM answers Bruno's question, or before the first PyPI upload if the name was taken.
